# Rebrickable Inventory API Research

This note records the Rebrickable set inventory API behavior that has already
been verified manually. It is intentionally limited to observed behavior and
does not design the internal inventory model yet.

## Endpoint

```text
GET /api/v3/lego/sets/{set_num}/parts/
```

Example set:

```text
42151-1
```

## Authentication

Requests use a Rebrickable API key via the `Authorization` header.

## Pagination

Observed pagination fields:

- `count`
- `next`
- `previous`
- `results`

For set `42151-1`, the response count was `164`. With `page_size=100`, the
response included a `next` URL pointing to page 2.

## Example Result Fields Observed

Observed fields on individual result entries included:

- `part.part_num`
- `part.name`
- `part.part_cat_id`
- `part.part_url`
- `part.part_img_url`
- `part.external_ids`
- `color.id`
- `color.name`
- `color.rgb`
- `color.is_trans`
- `quantity`
- `is_spare`
- `element_id`
- `set_num`
- `num_sets`

## Open Questions for LEG-002

- Which fields should belong to our internal inventory model?
- Should spare parts be included in usable inventory?
- Should Rebrickable IDs remain separate from our own domain model?
- Do we need `element_id` or only `part_num + color`?
- Which external IDs may be useful later for LDraw or 3D representation?
