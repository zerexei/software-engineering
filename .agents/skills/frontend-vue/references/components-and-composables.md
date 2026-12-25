## Guidelines

- Always author new SFCs with `<script setup lang="ts">`, typed `defineProps`, `defineEmits`, and `defineModel` where appropriate.
- Extract reusable reactive/async logic into `use*` composables that return `ref`/`computed` values and clean up side effects in `onUnmounted` or `onWatcherCleanup`.
- Prefer `computed` for derived state over `watch` syncing; use `shallowRef` for large non-mutated collections and `defineAsyncComponent` for heavy components.
- Use stable unique `:key` bindings on `v-for` lists and never combine `v-if` with `v-for` on the same element.

## Patterns

### Composable with Cleanup & Cancellation

```ts
import { onUnmounted, ref } from 'vue';

export function useFetch<T>(url: string) {
  const data = ref<T | null>(null);
  const error = ref<string | null>(null);
  const loading = ref(true);
  const controller = new AbortController();

  fetch(url, { signal: controller.signal })
    .then((res) => (res.ok ? res.json() : Promise.reject(new Error(`HTTP ${res.status}`))))
    .then((json: T) => { data.value = json; })
    .catch((err: unknown) => {
      if (err instanceof DOMException && err.name === 'AbortError') return;
      error.value = err instanceof Error ? err.message : 'Request failed';
    })
    .finally(() => { loading.value = false; });

  onUnmounted(() => controller.abort());
  return { data, error, loading };
}
```

## Verification

- Verify composables clean up listeners and abort in-flight requests on unmount.
- Verify `v-if` and `v-for` are never combined on the same element.
- Report failed or skipped checks.
