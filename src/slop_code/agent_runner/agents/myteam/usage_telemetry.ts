/** Usage-only telemetry for benchmark-managed PI sessions (PI >= 1.6.0).
 *
 * Never persist raw events: they may contain prompts, text, or credentials.
 * Reasoning is a subset of output; neither output totals nor costs are changed.
 */
import { appendFileSync } from "node:fs";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

type ObjectValue = Record<string, unknown>;

type Breakdown = {
    provider: string;
    api: string;
    model: string;
    responseId?: string;
    tokens: number;
};

function object(value: unknown): ObjectValue {
    return value !== null && typeof value === "object"
        ? value as ObjectValue
        : {};
}

function tokenCount(value: unknown): number | undefined {
    return typeof value === "number" && Number.isSafeInteger(value) && value >= 0
        ? value
        : undefined;
}

function breakdown(data: unknown): {
    tokens: number | undefined;
    responseId: string | undefined;
} {
    const event = object(data);
    const response = object(event.response);
    const usage = object(response.usage ?? event.usage);
    const tokens = tokenCount(object(usage.output_tokens_details).reasoning_tokens)
        ?? tokenCount(object(usage.completion_tokens_details).reasoning_tokens)
        ?? tokenCount(usage.reasoning_tokens)
        ?? tokenCount(object(event.usageMetadata).thoughtsTokenCount);
    const id = response.id ?? event.id ?? event.responseId;
    return { tokens, responseId: typeof id === "string" ? id : undefined };
}

export default function (pi: ExtensionAPI): void {
    pi.registerFlag("scb-usage-telemetry", {
        description: "Benchmark-managed usage-only JSONL artifact path",
        type: "string",
    });

    // One latest snapshot per response, not a sum of cumulative stream updates.
    // IDs keep retries and concurrent calls from donating usage to another reply.
    const pending = new Map<string, Breakdown>();
    pi.on("turn_start", () => pending.clear());
    pi.on("session_start", () => pending.clear());

    pi.on("provider_stream_event", (event) => {
        const { tokens, responseId } = breakdown(event.data);
        if (tokens === undefined) return;
        const key = JSON.stringify([
            event.provider, event.api, event.model, responseId ?? null,
        ]);
        pending.set(key, {
            provider: event.provider,
            api: event.api,
            model: event.model,
            responseId,
            tokens,
        });
    });

    pi.on("message_end", (event, ctx) => {
        const message = event.message;
        if (message.role !== "assistant") return;
        const candidates = [...pending.values()].filter((item) =>
            item.provider === message.provider && item.api === message.api
            && item.model === message.model);
        const exact = candidates.find((item) =>
            item.responseId !== undefined && item.responseId === message.responseId);
        // Some Google streams omit responseId. Only accept an unambiguous,
        // unidentified snapshot; never fall back to a different response's ID.
        const raw = exact ?? (candidates.length === 1
            && candidates[0].responseId === undefined ? candidates[0] : undefined);
        if (raw) {
            pending.delete(JSON.stringify([
                raw.provider, raw.api, raw.model, raw.responseId ?? null,
            ]));
        }
        const reasoning = raw?.tokens ?? tokenCount(message.usage.reasoning);
        const path = pi.getFlag("scb-usage-telemetry");
        if (typeof path === "string" && path) {
            try {
                appendFileSync(path, JSON.stringify({
                    session_id: ctx.sessionManager.getSessionId(),
                    response_id: message.responseId ?? null,
                    provider: message.provider,
                    api: message.api,
                    model: message.model,
                    input_tokens: message.usage.input,
                    cached_input_tokens: message.usage.cacheRead,
                    output_tokens: message.usage.output,
                    total_tokens: message.usage.totalTokens,
                    estimated_cost: message.usage.cost.total,
                    reasoning_output_tokens: reasoning ?? null,
                    provider_reasoning_output_tokens: raw?.tokens ?? null,
                    reasoning_source: raw ? "provider"
                        : reasoning !== undefined ? "pi" : "unavailable",
                }) + "\n", { encoding: "utf8", mode: 0o600 });
            } catch {
                // Keep telemetry failures nonfatal and never log event contents.
                console.error("SCB usage telemetry could not be written.");
            }
        }
        if (raw) {
            // The supported message_end transform is persisted in native logs.
            // myteam's existing parser and resume-delta logic read usage.reasoning.
            return {
                message: {
                    ...message,
                    usage: { ...message.usage, reasoning: raw.tokens },
                },
            };
        }
    });
}
