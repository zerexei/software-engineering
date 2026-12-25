## Guidelines

- Version public API routes under `/api/v1/...` using explicit route names and resource verbs.
- Validate all inbound payloads via `FormRequest` classes and pass only `$request->validated()` downstream.
- Serialize every API response through JSON `Resource` classes so internal schema columns are never leaked.
- Use `cursorPaginate()` (capped `per_page <= 100`) on growing tables and allow-list filter/sort columns explicitly.
- Render exceptions as RFC 7807 `application/problem+json` responses in `bootstrap/app.php` without leaking stack traces when `APP_DEBUG=false`.
- Attach correlation (`X-Request-ID`) and security headers via HTTP middleware.
- Never use `$request->all()`, return raw Eloquent models, or allow arbitrary `orderBy($request->sort)` input.

## Patterns

### Cursor Pagination & Safe Sort Allow-List

```php
$allowedSorts = ['created_at', 'total_cents'];
$sort = in_array($request->query('sort'), $allowedSorts, true)
    ? $request->query('sort')
    : 'created_at';

$perPage = min(max((int) $request->integer('per_page', 25), 1), 100);

$orders = Order::query()
    ->where('tenant_id', $request->user()->tenant_id)
    ->orderByDesc($sort)
    ->cursorPaginate($perPage);

return OrderResource::collection($orders);
```

### RFC 7807 Exception Rendering (`bootstrap/app.php`)

```php
$exceptions->render(function (DomainException $e, Request $request) {
    return response()->json([
        'type'     => 'https://api.example.com/errors/' . $e->errorCode(),
        'title'    => $e->title(),
        'status'   => $e->status(),
        'detail'   => $e->getMessage(),
        'instance' => $request->path(),
    ], $e->status(), ['Content-Type' => 'application/problem+json']);
});
```

## Verification

- Verify unvalidated fields are stripped and unknown sort columns fall back or return `422`.
- Verify API errors return `application/problem+json` with zero debug traces in production.
- Report failed or skipped checks.
