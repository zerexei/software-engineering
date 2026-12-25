## Guidelines

- **Outbound HTTP**: Always set explicit `Http::connectTimeout(2)->timeout(5)` and bounded `retry(3, ...)` with backoff only on transient idempotent failures.
- **Webhooks**: Verify HMAC signatures against the **raw** payload (`$request->getContent()`) using `hash_equals()`, check timestamp freshness, and persist event IDs idempotently.
- **Events & Queues**: Dispatch domain events after commit (`ShouldDispatchAfterCommit` / `afterCommit()`) to avoid phantom reads on Redis queue workers; configure `$tries`, `$backoff`, `$timeout`, and `failed()` handlers.
- **WebSockets (Reverb)**: Authenticate private channels in `routes/channels.php` verifying `tenant_id` membership before subscribing.
- Never dispatch jobs before transaction commit, verify webhooks on parsed `$request->all()`, or run external HTTP calls without timeouts.

## Patterns

### Resilient Outbound HTTP Call

```php
$response = Http::connectTimeout(2)
    ->timeout(5)
    ->retry(3, 500, fn ($e) => $e instanceof ConnectionException, throw: true)
    ->get("https://api.example.com/payments/{$paymentId}");
```

### Idempotent Queued Job (Redis)

```php
final class ProcessWebhookJob implements ShouldQueue
{
    use Dispatchable, InteractsWithQueue, Queueable, SerializesModels;

    public int $tries = 3;
    public array $backoff = [10, 30, 120];
    public int $timeout = 60;
    public bool $afterCommit = true;

    public function handle(): void
    {
        // Guard with unique processed_events insert inside DB::transaction()
    }

    public function failed(Throwable $e): void
    {
        Log::error('Webhook job failed permanently', ['error' => $e->getMessage()]);
    }
}
```

## Verification

- Verify tampered webhook signatures return `401` and duplicate events are safely ignored.
- Verify jobs dispatch only after DB commit and fail gracefully with retry backoff.
- Verify Reverb channel callbacks enforce `tenant_id` scoping.
- Report failed or skipped checks.
