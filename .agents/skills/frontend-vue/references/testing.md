## Guidelines

- Test rendered user behavior with Vitest + `@vue/test-utils`: assert visible text, emitted events, and accessible states rather than internal `ref` names.
- Use `await nextTick()` or `flushPromises()` after async state updates and mock API boundaries cleanly.
- Reserve Playwright E2E tests for critical user journeys using accessible locators (`getByRole`, `getByLabel`) and web-first assertions (never `waitForTimeout`).

## Patterns

### Vitest + Vue Test Utils Component Test

```ts
import { mount } from '@vue/test-utils';
import { expect, it } from 'vitest';
import SaveButton from './SaveButton.vue';

it('emits save when clicked', async () => {
  const wrapper = mount(SaveButton, { props: { title: 'Save' } });
  await wrapper.get('button').trigger('click');
  expect(wrapper.emitted('save')).toHaveLength(1);
});
```

## Verification

- Run `npx vitest run` and `npx vue-tsc --noEmit`.
- Run `npx playwright test` for critical E2E flows.
- Report failed or skipped checks.
