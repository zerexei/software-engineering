## Guidelines

- Validate forms with VeeValidate + Zod using `toTypedSchema(zodSchema)` so runtime validation and TypeScript types share one source of truth.
- Render validation errors inline beneath fields (`role="alert"`, `aria-invalid`, `aria-describedby`), disable submit while `isSubmitting`, and map server errors with `setErrors`.
- Use Shadcn Vue accessible primitives styled with semantic tokens (or `@adrelle/design-system` when present in `package.json`).
- Never duplicate validation rules separately from the Zod schema or silently swallow API validation responses.

## Patterns

### VeeValidate + Zod Form Setup

```ts
import { useForm } from 'vee-validate';
import { toTypedSchema } from '@vee-validate/zod';
import { z } from 'zod';

const schema = toTypedSchema(
  z.object({
    email: z.string().email('Enter a valid work email.'),
  }),
);

const { handleSubmit, errors, isSubmitting, defineField } = useForm({
  validationSchema: schema,
});
const [email, emailAttrs] = defineField('email');
```

## Verification

- Verify invalid inputs show inline accessible errors and block submission.
- Verify Shadcn Vue overlays preserve keyboard navigation and focus trapping.
- Report failed or skipped checks.
