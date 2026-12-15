# API Reference Template

> For every real endpoint, exactly these 6 sections.
> Forbidden: "planned" endpoints, hypothetical examples, hidden variables.
> Only endpoints that exist in the code and are reproducible.

## <Operation Title>

### 1. Method and Path

```text
GET /api/v1/<path>
```

### 2. Short Description

<one or two sentences>

### 3. Query Parameters

| Name | Type | Required | Description |
| ---- | ---- | -------- | ----------- |
| <...> | <...> | yes/no  | <...>       |

### 4. Request Body (POST/PUT/PATCH only)

```json
{ "field": "value" }
```

### 5. Response Body (success)

```json
{ "field": "value" }
```

### 6. Expected Errors

| Status | Error | Cause |
| ------ | ----- | ----- |
| <...>  | <...> | <...> |

Real examples based on tests. If a contract test exists, reference its path.
