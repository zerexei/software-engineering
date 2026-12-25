---
name: frontend-vue
description: Use when developing or testing Vue 3 components, composables, Pinia stores, Vue Router navigation or forms with TypeScript.
---

## Guidelines

- Use `<script setup lang="ts">` with typed `defineProps<T>()` and `defineEmits<T>()` across all SFCs; extract reusable reactive logic into `use*` composables.
- Manage shared app state with Pinia setup stores (`defineStore('id', () => { ... })`) and preserve reactivity with `storeToRefs()`.
- Define routes with Vue Router 4 using lazy-loaded components and `beforeEach` navigation guards for auth/role enforcement.
- Validate forms with VeeValidate + Zod (`toTypedSchema`), build accessible UI with Shadcn Vue and project tokens (or `@adrelle/design-system` when present), and centralize HTTP calls in Axios.
- Never use the Options API for new code, destructure reactive Pinia state without `storeToRefs()`, or mutate props directly.

## Patterns

### Typed SFC (`<script setup lang="ts">`)

```vue
<script setup lang="ts">
interface Props {
  title: string;
  loading?: boolean;
}

const props = withDefaults(defineProps<Props>(), { loading: false });
const emit = defineEmits<{ save: [] }>();
</script>

<template>
  <button type="button" :disabled="props.loading" @click="emit('save')">
    {{ props.title }}
  </button>
</template>
```

## Verification

- Run `npx vue-tsc --noEmit`, linter, and `npx vitest run`.
- Verify critical flows pass Playwright E2E checks (`npx playwright test`).
- Report failed or skipped checks.

## References

- [components-and-composables.md](references/components-and-composables.md) — Read when writing Vue 3 SFCs, custom `use*` composables, or optimizing reactivity/rendering.
- [routing-and-state.md](references/routing-and-state.md) — Read when configuring Vue Router 4 routes/guards, Pinia stores, or Axios API clients.
- [forms-and-ui.md](references/forms-and-ui.md) — Read when building forms with VeeValidate + Zod or integrating Shadcn Vue components.
- [testing.md](references/testing.md) — Read when writing Vitest + Vue Test Utils tests or Playwright E2E tests.
