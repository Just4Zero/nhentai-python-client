# nhentai_client

The `nhentai_client` package is an HTTPX2 client of the API the OpenAPI document describes.
datamodel-code-generator generated it from the document, together with the `nhentai_client.schema` models of the `pydantic_v2.BaseModel` backend.
Generation overwrites every file of the package, as it does the models: keep your code outside the package and regenerate the package instead of editing it; see [Regenerating](#regenerating).

HTTPX2 client generation is experimental.
The [runtime reference](_generated_docs/runtime.md) describes the settings, defaults, ownership, cancellation, replay, redirects, and transport costs of the clients.

## Quick start

```python
from nhentai_client import Client

with Client(base_url="https://nhentai.net") as client:
    result = client.default.api_root_api_v2_get()
```

`AsyncClient` has the same resources and methods, and each method is a coroutine:

```python
from nhentai_client import AsyncClient


async def main() -> None:
    async with AsyncClient(base_url="https://nhentai.net") as client:
        result = await client.default.api_root_api_v2_get()
```

A method returns the decoded body of a success response, of the type its signature declares.
Leaving the `with` or `async with` block closes the client, as `close()` or `aclose()` does; keep a streaming response only inside its own context.
Import options, bodies, errors, and response types from the public modules of the package.
`request_raw(method, url)` of a client sends a request outside the operations to an absolute URL and returns its raw response.

`Client` and `AsyncClient` take one keyword argument per security scheme an operation requires: `user_token` (API key), `api_key` (API key).
See [Authentication](_generated_docs/runtime.md#authentication) in the runtime reference.

## Base URL and servers

Without `base_url`, a call sends to the first server generation resolved for its operation, with the default of each server variable: `https://nhentai.net` for `default.api_root_api_v2_get`.
An operation's servers are the OpenAPI `servers` of the operation, its path item, or the document; one without them takes the `--client-default-base-url` of the generation.
`server=ServerSelection(index=..., variables={...})`, with `ServerSelection` from `nhentai_client.options`, picks another declared server by position and supplies its variables; `base_url=` replaces the servers with one URL.
`Client`, `AsyncClient`, `with_options`, and `RequestOptions` take both, and the nearest one given wins: a call's over its view's, and a view's over the client's.
Giving both on one of them raises `ConfigurationError`.

## Errors

```python
from nhentai_client import Client
from nhentai_client.errors import APIConnectionError, APIStatusError, NotFoundError

with Client(base_url="https://nhentai.net") as client:
    try:
        result = client.default.api_root_api_v2_get()
    except NotFoundError as error:
        print("not found:", error.body)
    except APIStatusError as error:
        print(error.status_code, error.body)
    except APIConnectionError as error:
        print(error)
```

A final status the operation does not declare as a success raises `APIStatusError`, or its subclass for the status: `BadRequestError` (400), `AuthenticationError` (401), `PermissionDeniedError` (403), `NotFoundError` (404), `ConflictError` (409), `UnprocessableEntityError` (422), `RateLimitError` (429), or `InternalServerError` (500 and above).
Its `body` is the payload decoded with the error schema the operation declares for the status, such as that of a `default` response, or else the bounded raw bytes; `status_code` and `headers` give the rest of the response.
A failure to reach the server raises `APIConnectionError`, after the retries it allows, and a timeout its subclass `APITimeoutError`.
Every exception of `nhentai_client.errors` derives from `SDKError`; the runtime reference describes the others.

## Operations

`Client` and `AsyncClient` hold the operations in resource attributes, as `client.<resource>.<method>`; an `AsyncClient` method takes the same arguments.
Each method declares its parameters, its body, and its options as keyword arguments.
A request body is given as `body=`, unless an operation's `body_arguments` is `both`.
An optional argument defaults to its schema's default, or to `UNSET`, which leaves it out of the request; `options=RequestOptions(...)` sets the settings of one call.
The signatures spell types as `resources/<resource>/_sync.py` imports them: from `nhentai_client.options`, the result types from `nhentai_client.types.<resource>`, `JSONValue`, the type of any JSON value, from `nhentai_client.types`, the `nhentai_client.schema` models, and the other public modules.
`--client-operations` takes the operation reference of each as its key.
The `with_response`, `with_raw_response`, and `with_streaming_response` attributes of a resource hold the same methods, returning the result with its response metadata, the raw response, or a block that streams the response.

### `client.default.api_root_api_v2_get`

`GET /api/v2`, operation reference `/paths/~1api~1v2/get`

```python
def api_root_api_v2_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ApiRootApiV2GetResponse: ...
```

### `client.default.get_pow_challenge_api_v2_pow_get`

`GET /api/v2/pow`, operation reference `/paths/~1api~1v2~1pow/get`

```python
def get_pow_challenge_api_v2_pow_get(
    *,
    action: str | None | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetPowChallengeApiV2PowGetResponse: ...
```

### `client.cdn.get_cdn_config_api_v2_cdn_get`

`GET /api/v2/cdn`, operation reference `/paths/~1api~1v2~1cdn/get`

```python
def get_cdn_config_api_v2_cdn_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetCdnConfigApiV2CdnGetResponse: ...
```

### `client.default.get_config_api_v2_config_get`

`GET /api/v2/config`, operation reference `/paths/~1api~1v2~1config/get`

```python
def get_config_api_v2_config_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetConfigApiV2ConfigGetResponse: ...
```

### `client.default.get_captcha_info_api_v2_captcha_get`

`GET /api/v2/captcha`, operation reference `/paths/~1api~1v2~1captcha/get`

```python
def get_captcha_info_api_v2_captcha_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetCaptchaInfoApiV2CaptchaGetResponse: ...
```

### `client.galleries.get_all_galleries_api_v2_galleries_get`

`GET /api/v2/galleries`, operation reference `/paths/~1api~1v2~1galleries/get`

```python
def get_all_galleries_api_v2_galleries_get(
    *,
    page: int = 1,
    per_page: int = 25,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetAllGalleriesApiV2GalleriesGetResponse: ...
```

### `client.galleries.get_galleries_by_tag_api_v2_galleries_tagged_get`

`GET /api/v2/galleries/tagged`, operation reference `/paths/~1api~1v2~1galleries~1tagged/get`

```python
def get_galleries_by_tag_api_v2_galleries_tagged_get(
    *,
    tag_id: int,
    sort: schema.GetGalleriesByTagApiV2GalleriesTaggedGetQuerySortParameter | UNSET = UNSET,
    page: int = 1,
    per_page: int = 25,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetGalleriesByTagApiV2GalleriesTaggedGetResponse: ...
```

### `client.galleries.get_popular_galleries_api_v2_galleries_popular_get`

`GET /api/v2/galleries/popular`, operation reference `/paths/~1api~1v2~1galleries~1popular/get`

```python
def get_popular_galleries_api_v2_galleries_popular_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetPopularGalleriesApiV2GalleriesPopularGetResponse: ...
```

### `client.galleries.get_random_gallery_api_v2_galleries_random_get`

`GET /api/v2/galleries/random`, operation reference `/paths/~1api~1v2~1galleries~1random/get`

```python
def get_random_gallery_api_v2_galleries_random_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetRandomGalleryApiV2GalleriesRandomGetResponse: ...
```

### `client.galleries.get_gallery_api_v2_galleries__gallery_id__get`

`GET /api/v2/galleries/{gallery_id}`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}/get`

```python
def get_gallery_api_v2_galleries__gallery_id__get(
    *,
    gallery_id: int,
    include: str = "",
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetGalleryApiV2GalleriesGalleryIdGetResponse: ...
```

### `client.galleries.get_related_galleries_api_v2_galleries__gallery_id__related_get`

`GET /api/v2/galleries/{gallery_id}/related`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1related/get`

```python
def get_related_galleries_api_v2_galleries__gallery_id__related_get(
    *,
    gallery_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetRelatedGalleriesApiV2GalleriesGalleryIdRelatedGetResponse: ...
```

### `client.galleries.check_favorite_api_v2_galleries__gallery_id__favorite_get`

`GET /api/v2/galleries/{gallery_id}/favorite`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1favorite/get`

```python
def check_favorite_api_v2_galleries__gallery_id__favorite_get(
    *,
    gallery_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CheckFavoriteApiV2GalleriesGalleryIdFavoriteGetResponse: ...
```

### `client.galleries.add_to_favorites_api_v2_galleries__gallery_id__favorite_post`

`POST /api/v2/galleries/{gallery_id}/favorite`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1favorite/post`

```python
def add_to_favorites_api_v2_galleries__gallery_id__favorite_post(
    *,
    gallery_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AddToFavoritesApiV2GalleriesGalleryIdFavoritePostResponse: ...
```

### `client.galleries.remove_from_favorites_api_v2_galleries__gallery_id__favorite_delete`

`DELETE /api/v2/galleries/{gallery_id}/favorite`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1favorite/delete`

```python
def remove_from_favorites_api_v2_galleries__gallery_id__favorite_delete(
    *,
    gallery_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RemoveFromFavoritesApiV2GalleriesGalleryIdFavoriteDeleteResponse: ...
```

### `client.galleries.submit_gallery_edit_api_v2_galleries__gallery_id__edit_post`

`POST /api/v2/galleries/{gallery_id}/edit`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1edit/post`, request body as `body=` only (`application/json`)

```python
def submit_gallery_edit_api_v2_galleries__gallery_id__edit_post(
    *,
    gallery_id: int,
    body: schema.SubmitEditRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> SubmitGalleryEditApiV2GalleriesGalleryIdEditPostResponse: ...
```

### `client.gts.list_gallery_suggestions_api_v2_galleries__gallery_id__suggestions_get`

`GET /api/v2/galleries/{gallery_id}/suggestions`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1suggestions/get`

```python
def list_gallery_suggestions_api_v2_galleries__gallery_id__suggestions_get(
    *,
    gallery_id: int,
    tier: str = "all",
    limit: int = 20,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListGallerySuggestionsApiV2GalleriesGalleryIdSuggestionsGetResponse: ...
```

### `client.gts.create_suggestion_api_v2_galleries__gallery_id__suggestions_post`

`POST /api/v2/galleries/{gallery_id}/suggestions`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1suggestions/post`, request body as `body=` only (`application/json`)

```python
def create_suggestion_api_v2_galleries__gallery_id__suggestions_post(
    *,
    gallery_id: int,
    body: schema.BodyCreateSuggestionApiV2GalleriesGalleryIdSuggestionsPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CreateSuggestionApiV2GalleriesGalleryIdSuggestionsPostResponse: ...
```

### `client.gts.list_gts_backlog_api_v2_gts_backlog_get`

`GET /api/v2/gts/backlog`, operation reference `/paths/~1api~1v2~1gts~1backlog/get`

```python
def list_gts_backlog_api_v2_gts_backlog_get(
    *,
    page: int = 1,
    per_page: int = 20,
    tag_id: int | None | UNSET = UNSET,
    action: str | None | UNSET = UNSET,
    sort_by: str = "starvation",
    sort: str = "asc",
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListGtsBacklogApiV2GtsBacklogGetResponse: ...
```

### `client.gts.list_new_tag_index_api_v2_gts_new_tags_get`

`GET /api/v2/gts/new-tags`, operation reference `/paths/~1api~1v2~1gts~1new-tags/get`

```python
def list_new_tag_index_api_v2_gts_new_tags_get(
    *,
    limit: int = 25,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListNewTagIndexApiV2GtsNewTagsGetResponse: ...
```

### `client.gts.vote_on_suggestion_api_v2_galleries__gallery_id__suggestions__suggestion_id__vote_post`

`POST /api/v2/galleries/{gallery_id}/suggestions/{suggestion_id}/vote`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1suggestions~1{suggestion_id}~1vote/post`, request body as `body=` only (`application/json`)

```python
def vote_on_suggestion_api_v2_galleries__gallery_id__suggestions__suggestion_id__vote_post(
    *,
    gallery_id: int,
    suggestion_id: UUID,
    body: schema.BodyVoteOnSuggestionApiV2GalleriesGalleryIdSuggestionsSuggestionIdVotePost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> VoteOnSuggestionApiV2GalleriesGalleryIdSuggestionsSuggestionIdVotePostResponse: ...
```

### `client.gts.withdraw_suggestion_api_v2_galleries__gallery_id__suggestions__suggestion_id__delete`

`DELETE /api/v2/galleries/{gallery_id}/suggestions/{suggestion_id}`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1suggestions~1{suggestion_id}/delete`

```python
def withdraw_suggestion_api_v2_galleries__gallery_id__suggestions__suggestion_id__delete(
    *,
    gallery_id: int,
    suggestion_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> WithdrawSuggestionApiV2GalleriesGalleryIdSuggestionsSuggestionIdDeleteResponse: ...
```

### `client.gts.list_pending_suggestions_api_v2_moderation_gts_get`

`GET /api/v2/moderation/gts`, operation reference `/paths/~1api~1v2~1moderation~1gts/get`

```python
def list_pending_suggestions_api_v2_moderation_gts_get(
    *,
    status: str = "pending",
    q: str | None | UNSET = UNSET,
    sort: str = "score",
    tag_type: str | None | UNSET = UNSET,
    page: int = 1,
    per_page: int = 25,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListPendingSuggestionsApiV2ModerationGtsGetResponse: ...
```

### `client.gts.accept_suggestion_api_v2_moderation_gts__suggestion_id__accept_post`

`POST /api/v2/moderation/gts/{suggestion_id}/accept`, operation reference `/paths/~1api~1v2~1moderation~1gts~1{suggestion_id}~1accept/post`, request body as `body=` only (`application/json`)

```python
def accept_suggestion_api_v2_moderation_gts__suggestion_id__accept_post(
    *,
    suggestion_id: UUID,
    body: schema.ResolveSuggestionRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AcceptSuggestionApiV2ModerationGtsSuggestionIdAcceptPostResponse: ...
```

### `client.gts.reject_suggestion_api_v2_moderation_gts__suggestion_id__reject_post`

`POST /api/v2/moderation/gts/{suggestion_id}/reject`, operation reference `/paths/~1api~1v2~1moderation~1gts~1{suggestion_id}~1reject/post`, request body as `body=` only (`application/json`)

```python
def reject_suggestion_api_v2_moderation_gts__suggestion_id__reject_post(
    *,
    suggestion_id: UUID,
    body: schema.ResolveSuggestionRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RejectSuggestionApiV2ModerationGtsSuggestionIdRejectPostResponse: ...
```

### `client.gts.revert_suggestion_api_v2_moderation_gts__suggestion_id__revert_post`

`POST /api/v2/moderation/gts/{suggestion_id}/revert`, operation reference `/paths/~1api~1v2~1moderation~1gts~1{suggestion_id}~1revert/post`

```python
def revert_suggestion_api_v2_moderation_gts__suggestion_id__revert_post(
    *,
    suggestion_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RevertSuggestionApiV2ModerationGtsSuggestionIdRevertPostResponse: ...
```

### `client.gts.moderation_create_tag_api_v2_moderation_tags_post`

`POST /api/v2/moderation/tags`, operation reference `/paths/~1api~1v2~1moderation~1tags/post`, request body as `body=` only (`application/json`)

```python
def moderation_create_tag_api_v2_moderation_tags_post(
    *,
    body: schema.CreateTagRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ModerationCreateTagApiV2ModerationTagsPostResponse: ...
```

### `client.galleries.issue_download_url_api_v2_galleries__gallery_id__download_post`

`POST /api/v2/galleries/{gallery_id}/download`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1download/post`

```python
def issue_download_url_api_v2_galleries__gallery_id__download_post(
    *,
    gallery_id: int,
    format: schema.IssueDownloadUrlApiV2GalleriesGalleryIdDownloadPostQueryFormatParameter | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> IssueDownloadUrlApiV2GalleriesGalleryIdDownloadPostResponse: ...
```

### `client.tags.get_tags_by_ids_api_v2_tags_ids_get`

`GET /api/v2/tags/ids`, operation reference `/paths/~1api~1v2~1tags~1ids/get`

```python
def get_tags_by_ids_api_v2_tags_ids_get(
    *,
    ids: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetTagsByIdsApiV2TagsIdsGetResponse: ...
```

### `client.tags.search_tags_api_v2_tags_search_post`

`POST /api/v2/tags/search`, operation reference `/paths/~1api~1v2~1tags~1search/post`, request body as `body=` only (`application/json`)

```python
def search_tags_api_v2_tags_search_post(
    *,
    body: schema.AutocompleteRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> SearchTagsApiV2TagsSearchPostResponse: ...
```

### `client.tags.get_tags_by_type_api_v2_tags__tag_type__get`

`GET /api/v2/tags/{tag_type}`, operation reference `/paths/~1api~1v2~1tags~1{tag_type}/get`

```python
def get_tags_by_type_api_v2_tags__tag_type__get(
    *,
    tag_type: str,
    sort: schema.GetTagsByTypeApiV2TagsTagTypeGetQuerySortParameter | UNSET = UNSET,
    page: int = 1,
    per_page: int = 25,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetTagsByTypeApiV2TagsTagTypeGetResponse: ...
```

### `client.tags.get_tag_by_slug_api_v2_tags__tag_type___slug__get`

`GET /api/v2/tags/{tag_type}/{slug}`, operation reference `/paths/~1api~1v2~1tags~1{tag_type}~1{slug}/get`

```python
def get_tag_by_slug_api_v2_tags__tag_type___slug__get(
    *,
    tag_type: str,
    slug: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetTagBySlugApiV2TagsTagTypeSlugGetResponse: ...
```

### `client.taxonomy.taxonomy_link_services_api_v2_taxonomy_link_services_get`

`GET /api/v2/taxonomy/link-services`, operation reference `/paths/~1api~1v2~1taxonomy~1link-services/get`

```python
def taxonomy_link_services_api_v2_taxonomy_link_services_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> TaxonomyLinkServicesApiV2TaxonomyLinkServicesGetResponse: ...
```

### `client.taxonomy.list_taxonomy_suggestions_api_v2_taxonomy_get`

`GET /api/v2/taxonomy`, operation reference `/paths/~1api~1v2~1taxonomy/get`

```python
def list_taxonomy_suggestions_api_v2_taxonomy_get(
    *,
    tier: str = "all",
    page: int = 1,
    per_page: int = 50,
    q: str | None | UNSET = UNSET,
    target_tag_id: int | None | UNSET = UNSET,
    sort_by: str = "score",
    sort: str = "desc",
    action: str | None | UNSET = UNSET,
    discussion: str | None | UNSET = UNSET,
    edited: str | None | UNSET = UNSET,
    review: str | None | UNSET = UNSET,
    held: str | None | UNSET = UNSET,
    tag_type: str | None | UNSET = UNSET,
    examples: str | None | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListTaxonomySuggestionsApiV2TaxonomyGetResponse: ...
```

### `client.taxonomy.create_taxonomy_suggestion_api_v2_taxonomy_post`

`POST /api/v2/taxonomy`, operation reference `/paths/~1api~1v2~1taxonomy/post`, request body as `body=` only (`application/json`)

```python
def create_taxonomy_suggestion_api_v2_taxonomy_post(
    *,
    body: schema.BodyCreateTaxonomySuggestionApiV2TaxonomyPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CreateTaxonomySuggestionApiV2TaxonomyPostResponse: ...
```

### `client.taxonomy.get_taxonomy_suggestion_stats_api_v2_taxonomy_stats_get`

`GET /api/v2/taxonomy/stats`, operation reference `/paths/~1api~1v2~1taxonomy~1stats/get`

```python
def get_taxonomy_suggestion_stats_api_v2_taxonomy_stats_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetTaxonomySuggestionStatsApiV2TaxonomyStatsGetResponse: ...
```

### `client.taxonomy.list_resolved_taxonomy_suggestions_api_v2_taxonomy_resolved_get`

`GET /api/v2/taxonomy/resolved`, operation reference `/paths/~1api~1v2~1taxonomy~1resolved/get`

```python
def list_resolved_taxonomy_suggestions_api_v2_taxonomy_resolved_get(
    *,
    status: str = "all",
    q: str | None | UNSET = UNSET,
    discussion: str | None | UNSET = UNSET,
    edited: str | None | UNSET = UNSET,
    review: str | None | UNSET = UNSET,
    tag_type: str | None | UNSET = UNSET,
    examples: str | None | UNSET = UNSET,
    action: str | None | UNSET = UNSET,
    sort_by: str = "resolved_at",
    sort: str = "desc",
    page: int = 1,
    per_page: int = 25,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListResolvedTaxonomySuggestionsApiV2TaxonomyResolvedGetResponse: ...
```

### `client.taxonomy.get_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__get`

`GET /api/v2/taxonomy/{suggestion_id}`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}/get`

```python
def get_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__get(
    *,
    suggestion_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetTaxonomySuggestionApiV2TaxonomySuggestionIdGetResponse: ...
```

### `client.taxonomy.remove_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__delete`

`DELETE /api/v2/taxonomy/{suggestion_id}`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}/delete`

```python
def remove_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__delete(
    *,
    suggestion_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RemoveTaxonomySuggestionApiV2TaxonomySuggestionIdDeleteResponse: ...
```

### `client.taxonomy.edit_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__patch`

`PATCH /api/v2/taxonomy/{suggestion_id}`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}/patch`, request body as `body=` only (`application/json`)

```python
def edit_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__patch(
    *,
    suggestion_id: UUID,
    body: schema.BodyEditTaxonomySuggestionApiV2TaxonomySuggestionIdPatch,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> EditTaxonomySuggestionApiV2TaxonomySuggestionIdPatchResponse: ...
```

### `client.taxonomy.list_taxonomy_comments_api_v2_taxonomy__suggestion_id__comments_get`

`GET /api/v2/taxonomy/{suggestion_id}/comments`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1comments/get`

```python
def list_taxonomy_comments_api_v2_taxonomy__suggestion_id__comments_get(
    *,
    suggestion_id: UUID,
    page: int = 1,
    per_page: int = 50,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListTaxonomyCommentsApiV2TaxonomySuggestionIdCommentsGetResponse: ...
```

### `client.taxonomy.create_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments_post`

`POST /api/v2/taxonomy/{suggestion_id}/comments`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1comments/post`, request body as `body=` only (`application/json`)

```python
def create_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments_post(
    *,
    suggestion_id: UUID,
    body: schema.BodyCreateTaxonomyCommentApiV2TaxonomySuggestionIdCommentsPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CreateTaxonomyCommentApiV2TaxonomySuggestionIdCommentsPostResponse: ...
```

### `client.taxonomy.delete_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments__comment_id__delete`

`DELETE /api/v2/taxonomy/{suggestion_id}/comments/{comment_id}`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1comments~1{comment_id}/delete`

```python
def delete_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments__comment_id__delete(
    *,
    suggestion_id: UUID,
    comment_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> DeleteTaxonomyCommentApiV2TaxonomySuggestionIdCommentsCommentIdDeleteResponse: ...
```

### `client.taxonomy.list_taxonomy_examples_api_v2_taxonomy__suggestion_id__examples_get`

`GET /api/v2/taxonomy/{suggestion_id}/examples`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1examples/get`

```python
def list_taxonomy_examples_api_v2_taxonomy__suggestion_id__examples_get(
    *,
    suggestion_id: UUID,
    page: int = 1,
    per_page: int = 20,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListTaxonomyExamplesApiV2TaxonomySuggestionIdExamplesGetResponse: ...
```

### `client.taxonomy.add_taxonomy_example_api_v2_taxonomy__suggestion_id__examples_post`

`POST /api/v2/taxonomy/{suggestion_id}/examples`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1examples/post`, request body as `body=` only (`application/json`)

```python
def add_taxonomy_example_api_v2_taxonomy__suggestion_id__examples_post(
    *,
    suggestion_id: UUID,
    body: schema.TaxonomyExampleRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AddTaxonomyExampleApiV2TaxonomySuggestionIdExamplesPostResponse: ...
```

### `client.taxonomy.remove_taxonomy_example_api_v2_taxonomy__suggestion_id__examples__gallery_id__delete`

`DELETE /api/v2/taxonomy/{suggestion_id}/examples/{gallery_id}`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1examples~1{gallery_id}/delete`

```python
def remove_taxonomy_example_api_v2_taxonomy__suggestion_id__examples__gallery_id__delete(
    *,
    suggestion_id: UUID,
    gallery_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RemoveTaxonomyExampleApiV2TaxonomySuggestionIdExamplesGalleryIdDeleteResponse: ...
```

### `client.taxonomy.remove_tag_link_api_v2_moderation_tags__tag_id__links__link_id__delete`

`DELETE /api/v2/moderation/tags/{tag_id}/links/{link_id}`, operation reference `/paths/~1api~1v2~1moderation~1tags~1{tag_id}~1links~1{link_id}/delete`

```python
def remove_tag_link_api_v2_moderation_tags__tag_id__links__link_id__delete(
    *,
    tag_id: int,
    link_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RemoveTagLinkApiV2ModerationTagsTagIdLinksLinkIdDeleteResponse: ...
```

### `client.taxonomy.flag_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments__comment_id__flag_post`

`POST /api/v2/taxonomy/{suggestion_id}/comments/{comment_id}/flag`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1comments~1{comment_id}~1flag/post`, request body as `body=` only (`application/json`)

```python
def flag_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments__comment_id__flag_post(
    *,
    suggestion_id: UUID,
    comment_id: UUID,
    body: schema.FlagTaxonomyCommentRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> FlagTaxonomyCommentApiV2TaxonomySuggestionIdCommentsCommentIdFlagPostResponse: ...
```

### `client.taxonomy.vote_on_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__vote_post`

`POST /api/v2/taxonomy/{suggestion_id}/vote`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1vote/post`, request body as `body=` only (`application/json`)

```python
def vote_on_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__vote_post(
    *,
    suggestion_id: UUID,
    body: schema.BodyVoteOnTaxonomySuggestionApiV2TaxonomySuggestionIdVotePost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> VoteOnTaxonomySuggestionApiV2TaxonomySuggestionIdVotePostResponse: ...
```

### `client.taxonomy.list_taxonomy_edits_api_v2_taxonomy__suggestion_id__edits_get`

`GET /api/v2/taxonomy/{suggestion_id}/edits`, operation reference `/paths/~1api~1v2~1taxonomy~1{suggestion_id}~1edits/get`

```python
def list_taxonomy_edits_api_v2_taxonomy__suggestion_id__edits_get(
    *,
    suggestion_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListTaxonomyEditsApiV2TaxonomySuggestionIdEditsGetResponse: ...
```

### `client.taxonomy.accept_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__accept_post`

`POST /api/v2/moderation/taxonomy/{suggestion_id}/accept`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1{suggestion_id}~1accept/post`, request body as `body=` only (`application/json`)

```python
def accept_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__accept_post(
    *,
    suggestion_id: UUID,
    body: schema.ResolveTaxonomySuggestionRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AcceptTaxonomySuggestionApiV2ModerationTaxonomySuggestionIdAcceptPostResponse: ...
```

### `client.taxonomy.delete_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__delete`

`DELETE /api/v2/moderation/taxonomy/{suggestion_id}`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1{suggestion_id}/delete`

```python
def delete_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__delete(
    *,
    suggestion_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> DeleteTaxonomySuggestionApiV2ModerationTaxonomySuggestionIdDeleteResponse: ...
```

### `client.taxonomy.reject_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__reject_post`

`POST /api/v2/moderation/taxonomy/{suggestion_id}/reject`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1{suggestion_id}~1reject/post`, request body as `body=` only (`application/json`)

```python
def reject_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__reject_post(
    *,
    suggestion_id: UUID,
    body: schema.ResolveTaxonomySuggestionRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RejectTaxonomySuggestionApiV2ModerationTaxonomySuggestionIdRejectPostResponse: ...
```

### `client.taxonomy.review_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__review_post`

`POST /api/v2/moderation/taxonomy/{suggestion_id}/review`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1{suggestion_id}~1review/post`, request body as `body=` only (`application/json`)

```python
def review_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__review_post(
    *,
    suggestion_id: UUID,
    body: schema.TaxonomyReviewRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ReviewTaxonomySuggestionApiV2ModerationTaxonomySuggestionIdReviewPostResponse: ...
```

### `client.taxonomy.unreview_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__review_delete`

`DELETE /api/v2/moderation/taxonomy/{suggestion_id}/review`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1{suggestion_id}~1review/delete`

```python
def unreview_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__review_delete(
    *,
    suggestion_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UnreviewTaxonomySuggestionApiV2ModerationTaxonomySuggestionIdReviewDeleteResponse: ...
```

### `client.taxonomy.lock_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__lock_put`

`PUT /api/v2/moderation/taxonomy/{suggestion_id}/lock`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1{suggestion_id}~1lock/put`, request body as `body=` only (`application/json`)

```python
def lock_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__lock_put(
    *,
    suggestion_id: UUID,
    body: schema.TaxonomyLockRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> LockTaxonomySuggestionApiV2ModerationTaxonomySuggestionIdLockPutResponse: ...
```

### `client.comments.get_gallery_comments_api_v2_galleries__gallery_id__comments_get`

`GET /api/v2/galleries/{gallery_id}/comments`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1comments/get`

```python
def get_gallery_comments_api_v2_galleries__gallery_id__comments_get(
    *,
    gallery_id: int,
    page: int = 1,
    per_page: int = 50,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetGalleryCommentsApiV2GalleriesGalleryIdCommentsGetResponse: ...
```

### `client.comments.create_comment_api_v2_galleries__gallery_id__comments_post`

`POST /api/v2/galleries/{gallery_id}/comments`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1comments/post`, request body as `body=` only (`application/json`)

```python
def create_comment_api_v2_galleries__gallery_id__comments_post(
    *,
    gallery_id: int,
    body: schema.BodyCreateCommentApiV2GalleriesGalleryIdCommentsPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CreateCommentApiV2GalleriesGalleryIdCommentsPostResponse: ...
```

### `client.comments.get_gallery_comment_count_api_v2_galleries__gallery_id__comments_count_get`

`GET /api/v2/galleries/{gallery_id}/comments/count`, operation reference `/paths/~1api~1v2~1galleries~1{gallery_id}~1comments~1count/get`

```python
def get_gallery_comment_count_api_v2_galleries__gallery_id__comments_count_get(
    *,
    gallery_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetGalleryCommentCountApiV2GalleriesGalleryIdCommentsCountGetResponse: ...
```

### `client.comments.delete_comment_api_v2_comments__comment_id__delete`

`DELETE /api/v2/comments/{comment_id}`, operation reference `/paths/~1api~1v2~1comments~1{comment_id}/delete`

```python
def delete_comment_api_v2_comments__comment_id__delete(
    *,
    comment_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> DeleteCommentApiV2CommentsCommentIdDeleteResponse: ...
```

### `client.comments.flag_comment_api_v2_comments__comment_id__flag_post`

`POST /api/v2/comments/{comment_id}/flag`, operation reference `/paths/~1api~1v2~1comments~1{comment_id}~1flag/post`, request body as `body=` only (`application/json`)

```python
def flag_comment_api_v2_comments__comment_id__flag_post(
    *,
    comment_id: int,
    body: schema.FlagCommentRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> FlagCommentApiV2CommentsCommentIdFlagPostResponse: ...
```

### `client.search.search_galleries_api_v2_search_get`

`GET /api/v2/search`, operation reference `/paths/~1api~1v2~1search/get`

```python
def search_galleries_api_v2_search_get(
    *,
    query: str,
    sort: schema.SearchGalleriesApiV2SearchGetQuerySortParameter | UNSET = UNSET,
    page: int = 1,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> SearchGalleriesApiV2SearchGetResponse: ...
```

### `client.user.get_me_api_v2_user_get`

`GET /api/v2/user`, operation reference `/paths/~1api~1v2~1user/get`

```python
def get_me_api_v2_user_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetMeApiV2UserGetResponse: ...
```

### `client.user.update_profile_api_v2_user_put`

`PUT /api/v2/user`, operation reference `/paths/~1api~1v2~1user/put`, request body as `body=` only (`application/json`)

```python
def update_profile_api_v2_user_put(
    *,
    body: schema.UpdateProfileRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UpdateProfileApiV2UserPutResponse: ...
```

### `client.user.delete_account_api_v2_user_delete`

`DELETE /api/v2/user`, operation reference `/paths/~1api~1v2~1user/delete`, request body as `body=` only (`application/json`)

```python
def delete_account_api_v2_user_delete(
    *,
    body: schema.DeleteProfileRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> DeleteAccountApiV2UserDeleteResponse: ...
```

### `client.user.upload_avatar_api_v2_user_avatar_post`

`POST /api/v2/user/avatar`, operation reference `/paths/~1api~1v2~1user~1avatar/post`, request body as `body=` only (`multipart/form-data`)

```python
def upload_avatar_api_v2_user_avatar_post(
    *,
    body: MultipartBody[schema.CropX | schema.CropY | schema.CropWidth | schema.CropHeight | JSONValue | None],
    media_type: Literal["multipart/form-data"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UploadAvatarApiV2UserAvatarPostResponse: ...
```

### `client.user.list_api_keys_api_v2_user_keys_get`

`GET /api/v2/user/keys`, operation reference `/paths/~1api~1v2~1user~1keys/get`

```python
def list_api_keys_api_v2_user_keys_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListApiKeysApiV2UserKeysGetResponse: ...
```

### `client.user.create_api_key_api_v2_user_keys_post`

`POST /api/v2/user/keys`, operation reference `/paths/~1api~1v2~1user~1keys/post`, request body as `body=` only (`application/json`)

```python
def create_api_key_api_v2_user_keys_post(
    *,
    body: schema.BodyCreateApiKeyApiV2UserKeysPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CreateApiKeyApiV2UserKeysPostResponse: ...
```

### `client.user.revoke_api_key_api_v2_user_keys__key_id__delete`

`DELETE /api/v2/user/keys/{key_id}`, operation reference `/paths/~1api~1v2~1user~1keys~1{key_id}/delete`

```python
def revoke_api_key_api_v2_user_keys__key_id__delete(
    *,
    key_id: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RevokeApiKeyApiV2UserKeysKeyIdDeleteResponse: ...
```

### `client.favorites.get_favorites_api_v2_favorites_get`

`GET /api/v2/favorites`, operation reference `/paths/~1api~1v2~1favorites/get`

```python
def get_favorites_api_v2_favorites_get(
    *,
    q: str | None | UNSET = UNSET,
    sort: schema.GetFavoritesApiV2FavoritesGetQuerySortParameter | UNSET = UNSET,
    page: int = 1,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetFavoritesApiV2FavoritesGetResponse: ...
```

### `client.favorites.get_random_favorite_api_v2_favorites_random_get`

`GET /api/v2/favorites/random`, operation reference `/paths/~1api~1v2~1favorites~1random/get`

```python
def get_random_favorite_api_v2_favorites_random_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetRandomFavoriteApiV2FavoritesRandomGetResponse: ...
```

### `client.blacklist.get_blacklist_api_v2_blacklist_get`

`GET /api/v2/blacklist`, operation reference `/paths/~1api~1v2~1blacklist/get`

```python
def get_blacklist_api_v2_blacklist_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetBlacklistApiV2BlacklistGetResponse: ...
```

### `client.blacklist.update_blacklist_api_v2_blacklist_post`

`POST /api/v2/blacklist`, operation reference `/paths/~1api~1v2~1blacklist/post`, request body as `body=` only (`application/json`)

```python
def update_blacklist_api_v2_blacklist_post(
    *,
    body: schema.BlacklistUpdateRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UpdateBlacklistApiV2BlacklistPostResponse: ...
```

### `client.blacklist.get_blacklist_ids_api_v2_blacklist_ids_get`

`GET /api/v2/blacklist/ids`, operation reference `/paths/~1api~1v2~1blacklist~1ids/get`

```python
def get_blacklist_ids_api_v2_blacklist_ids_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetBlacklistIdsApiV2BlacklistIdsGetResponse: ...
```

### `client.users.get_user_profile_api_v2_users__user_id___slug__get`

`GET /api/v2/users/{user_id}/{slug}`, operation reference `/paths/~1api~1v2~1users~1{user_id}~1{slug}/get`

```python
def get_user_profile_api_v2_users__user_id___slug__get(
    *,
    user_id: int,
    slug: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetUserProfileApiV2UsersUserIdSlugGetResponse: ...
```

### `client.users.flag_user_api_v2_users__user_id__flag_post`

`POST /api/v2/users/{user_id}/flag`, operation reference `/paths/~1api~1v2~1users~1{user_id}~1flag/post`, request body as `body=` only (`application/json`)

```python
def flag_user_api_v2_users__user_id__flag_post(
    *,
    user_id: int,
    body: schema.FlagUserRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> FlagUserApiV2UsersUserIdFlagPostResponse: ...
```

### `client.auth.login_api_v2_auth_login_post`

`POST /api/v2/auth/login`, operation reference `/paths/~1api~1v2~1auth~1login/post`, request body as `body=` only (`application/json`)

```python
def login_api_v2_auth_login_post(
    *,
    body: schema.BodyLoginApiV2AuthLoginPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> LoginApiV2AuthLoginPostResponse: ...
```

### `client.auth.register_api_v2_auth_register_post`

`POST /api/v2/auth/register`, operation reference `/paths/~1api~1v2~1auth~1register/post`, request body as `body=` only (`application/json`)

```python
def register_api_v2_auth_register_post(
    *,
    body: schema.BodyRegisterApiV2AuthRegisterPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RegisterApiV2AuthRegisterPostResponse: ...
```

### `client.auth.refresh_api_v2_auth_refresh_post`

`POST /api/v2/auth/refresh`, operation reference `/paths/~1api~1v2~1auth~1refresh/post`, request body as `body=` only (`application/json`)

```python
def refresh_api_v2_auth_refresh_post(
    *,
    body: schema.BodyRefreshApiV2AuthRefreshPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RefreshApiV2AuthRefreshPostResponse: ...
```

### `client.auth.logout_api_v2_auth_logout_post`

`POST /api/v2/auth/logout`, operation reference `/paths/~1api~1v2~1auth~1logout/post`, request body as `body=` only (`application/json`)

```python
def logout_api_v2_auth_logout_post(
    *,
    body: schema.BodyLogoutApiV2AuthLogoutPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> LogoutApiV2AuthLogoutPostResponse: ...
```

### `client.auth.logout_all_api_v2_auth_logout_all_post`

`POST /api/v2/auth/logout/all`, operation reference `/paths/~1api~1v2~1auth~1logout~1all/post`

```python
def logout_all_api_v2_auth_logout_all_post(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> LogoutAllApiV2AuthLogoutAllPostResponse: ...
```

### `client.auth.get_sessions_api_v2_auth_sessions_get`

`GET /api/v2/auth/sessions`, operation reference `/paths/~1api~1v2~1auth~1sessions/get`

```python
def get_sessions_api_v2_auth_sessions_get(
    *,
    x_refresh_token: str | None | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetSessionsApiV2AuthSessionsGetResponse: ...
```

### `client.auth.revoke_session_api_v2_auth_sessions__session_id__delete`

`DELETE /api/v2/auth/sessions/{session_id}`, operation reference `/paths/~1api~1v2~1auth~1sessions~1{session_id}/delete`

```python
def revoke_session_api_v2_auth_sessions__session_id__delete(
    *,
    session_id: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RevokeSessionApiV2AuthSessionsSessionIdDeleteResponse: ...
```

### `client.auth.request_password_reset_api_v2_auth_reset_post`

`POST /api/v2/auth/reset`, operation reference `/paths/~1api~1v2~1auth~1reset/post`, request body as `body=` only (`application/json`)

```python
def request_password_reset_api_v2_auth_reset_post(
    *,
    body: schema.BodyRequestPasswordResetApiV2AuthResetPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RequestPasswordResetApiV2AuthResetPostResponse: ...
```

### `client.auth.confirm_password_reset_api_v2_auth_reset_confirm_post`

`POST /api/v2/auth/reset/confirm`, operation reference `/paths/~1api~1v2~1auth~1reset~1confirm/post`, request body as `body=` only (`application/json`)

```python
def confirm_password_reset_api_v2_auth_reset_confirm_post(
    *,
    body: schema.BodyConfirmPasswordResetApiV2AuthResetConfirmPost,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ConfirmPasswordResetApiV2AuthResetConfirmPostResponse: ...
```

### `client.moderation.lookup_ip_api_v2_moderation_ip__ip__get`

`GET /api/v2/moderation/ip/{ip}`, operation reference `/paths/~1api~1v2~1moderation~1ip~1{ip}/get`

```python
def lookup_ip_api_v2_moderation_ip__ip__get(
    *,
    ip: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> LookupIpApiV2ModerationIpIpGetResponse: ...
```

### `client.moderation.search_users_api_v2_moderation_users_get`

`GET /api/v2/moderation/users`, operation reference `/paths/~1api~1v2~1moderation~1users/get`

```python
def search_users_api_v2_moderation_users_get(
    *,
    q: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> SearchUsersApiV2ModerationUsersGetResponse: ...
```

### `client.moderation.get_user_mod_info_api_v2_moderation_users__user_id__get`

`GET /api/v2/moderation/users/{user_id}`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}/get`

```python
def get_user_mod_info_api_v2_moderation_users__user_id__get(
    *,
    user_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetUserModInfoApiV2ModerationUsersUserIdGetResponse: ...
```

### `client.moderation.delete_user_api_v2_moderation_users__user_id__delete`

`DELETE /api/v2/moderation/users/{user_id}`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}/delete`, request body as `body=` only (`application/json`)

```python
def delete_user_api_v2_moderation_users__user_id__delete(
    *,
    user_id: int,
    body: schema.AdminDeleteUserRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> DeleteUserApiV2ModerationUsersUserIdDeleteResponse: ...
```

### `client.moderation.get_roles_catalog_api_v2_moderation_roles_get`

`GET /api/v2/moderation/roles`, operation reference `/paths/~1api~1v2~1moderation~1roles/get`

```python
def get_roles_catalog_api_v2_moderation_roles_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetRolesCatalogApiV2ModerationRolesGetResponse: ...
```

### `client.moderation.set_user_roles_api_v2_moderation_users__user_id__roles_put`

`PUT /api/v2/moderation/users/{user_id}/roles`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1roles/put`, request body as `body=` only (`application/json`)

```python
def set_user_roles_api_v2_moderation_users__user_id__roles_put(
    *,
    user_id: int,
    body: schema.SetUserRolesRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> SetUserRolesApiV2ModerationUsersUserIdRolesPutResponse: ...
```

### `client.moderation.shadowban_user_api_v2_moderation_users__user_id__shadowban_put`

`PUT /api/v2/moderation/users/{user_id}/shadowban`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1shadowban/put`, request body as `body=` only (`application/json`)

```python
def shadowban_user_api_v2_moderation_users__user_id__shadowban_put(
    *,
    user_id: int,
    body: schema.ShadowbanUserApiV2ModerationUsersUserIdShadowbanPutRequest | UNSET = UNSET,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ShadowbanUserApiV2ModerationUsersUserIdShadowbanPutResponse: ...
```

### `client.moderation.unshadowban_user_api_v2_moderation_users__user_id__shadowban_delete`

`DELETE /api/v2/moderation/users/{user_id}/shadowban`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1shadowban/delete`, request body as `body=` only (`application/json`)

```python
def unshadowban_user_api_v2_moderation_users__user_id__shadowban_delete(
    *,
    user_id: int,
    body: schema.UnshadowbanUserApiV2ModerationUsersUserIdShadowbanDeleteRequest | UNSET = UNSET,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UnshadowbanUserApiV2ModerationUsersUserIdShadowbanDeleteResponse: ...
```

### `client.moderation.list_user_moderation_events_api_v2_moderation_users__user_id__events_get`

`GET /api/v2/moderation/users/{user_id}/events`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1events/get`

```python
def list_user_moderation_events_api_v2_moderation_users__user_id__events_get(
    *,
    user_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListUserModerationEventsApiV2ModerationUsersUserIdEventsGetResponse: ...
```

### `client.moderation.list_moderation_events_api_v2_moderation_events_get`

`GET /api/v2/moderation/events`, operation reference `/paths/~1api~1v2~1moderation~1events/get`

```python
def list_moderation_events_api_v2_moderation_events_get(
    *,
    page: int = 1,
    per_page: int = 50,
    source: schema.ListModerationEventsApiV2ModerationEventsGetQuerySourceParameter1 | None | UNSET = UNSET,
    category: schema.ListModerationEventsApiV2ModerationEventsGetQueryCategoryParameter1 | None | UNSET = UNSET,
    action: schema.ListModerationEventsApiV2ModerationEventsGetQueryActionParameter1 | None | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListModerationEventsApiV2ModerationEventsGetResponse: ...
```

### `client.moderation.admin_clear_about_api_v2_moderation_users__user_id__about_delete`

`DELETE /api/v2/moderation/users/{user_id}/about`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1about/delete`

```python
def admin_clear_about_api_v2_moderation_users__user_id__about_delete(
    *,
    user_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AdminClearAboutApiV2ModerationUsersUserIdAboutDeleteResponse: ...
```

### `client.moderation.admin_reset_avatar_api_v2_moderation_users__user_id__avatar_delete`

`DELETE /api/v2/moderation/users/{user_id}/avatar`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1avatar/delete`

```python
def admin_reset_avatar_api_v2_moderation_users__user_id__avatar_delete(
    *,
    user_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AdminResetAvatarApiV2ModerationUsersUserIdAvatarDeleteResponse: ...
```

### `client.moderation.admin_set_username_api_v2_moderation_users__user_id__username_put`

`PUT /api/v2/moderation/users/{user_id}/username`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1username/put`, request body as `body=` only (`application/json`)

```python
def admin_set_username_api_v2_moderation_users__user_id__username_put(
    *,
    user_id: int,
    body: schema.AdminSetUsernameRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AdminSetUsernameApiV2ModerationUsersUserIdUsernamePutResponse: ...
```

### `client.moderation.admin_set_password_api_v2_moderation_users__user_id__password_put`

`PUT /api/v2/moderation/users/{user_id}/password`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1password/put`, request body as `body=` only (`application/json`)

```python
def admin_set_password_api_v2_moderation_users__user_id__password_put(
    *,
    user_id: int,
    body: schema.AdminSetPasswordRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AdminSetPasswordApiV2ModerationUsersUserIdPasswordPutResponse: ...
```

### `client.moderation.admin_send_password_reset_api_v2_moderation_users__user_id__password_reset_post`

`POST /api/v2/moderation/users/{user_id}/password-reset`, operation reference `/paths/~1api~1v2~1moderation~1users~1{user_id}~1password-reset/post`

```python
def admin_send_password_reset_api_v2_moderation_users__user_id__password_reset_post(
    *,
    user_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> AdminSendPasswordResetApiV2ModerationUsersUserIdPasswordResetPostResponse: ...
```

### `client.moderation.list_hidden_galleries_api_v2_moderation_galleries_hidden_get`

`GET /api/v2/moderation/galleries/hidden`, operation reference `/paths/~1api~1v2~1moderation~1galleries~1hidden/get`

```python
def list_hidden_galleries_api_v2_moderation_galleries_hidden_get(
    *,
    reason: schema.ListHiddenGalleriesApiV2ModerationGalleriesHiddenGetQueryReasonParameter1 | Literal["none"] | None | UNSET = UNSET,
    q: str | None | UNSET = UNSET,
    page: int = 1,
    per_page: int = 25,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListHiddenGalleriesApiV2ModerationGalleriesHiddenGetResponse: ...
```

### `client.moderation.bulk_hide_check_api_v2_moderation_galleries_hidden_bulk_check_post`

`POST /api/v2/moderation/galleries/hidden/bulk/check`, operation reference `/paths/~1api~1v2~1moderation~1galleries~1hidden~1bulk~1check/post`, request body as `body=` only (`application/json`)

```python
def bulk_hide_check_api_v2_moderation_galleries_hidden_bulk_check_post(
    *,
    body: schema.BulkHideCheckRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkHideCheckApiV2ModerationGalleriesHiddenBulkCheckPostResponse: ...
```

### `client.moderation.bulk_hide_galleries_api_v2_moderation_galleries_hidden_bulk_hide_post`

`POST /api/v2/moderation/galleries/hidden/bulk/hide`, operation reference `/paths/~1api~1v2~1moderation~1galleries~1hidden~1bulk~1hide/post`, request body as `body=` only (`application/json`)

```python
def bulk_hide_galleries_api_v2_moderation_galleries_hidden_bulk_hide_post(
    *,
    body: schema.BulkHideRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkHideGalleriesApiV2ModerationGalleriesHiddenBulkHidePostResponse: ...
```

### `client.moderation.bulk_set_hidden_reason_api_v2_moderation_galleries_hidden_bulk_reason_post`

`POST /api/v2/moderation/galleries/hidden/bulk/reason`, operation reference `/paths/~1api~1v2~1moderation~1galleries~1hidden~1bulk~1reason/post`, request body as `body=` only (`application/json`)

```python
def bulk_set_hidden_reason_api_v2_moderation_galleries_hidden_bulk_reason_post(
    *,
    body: schema.BulkHiddenReasonRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkSetHiddenReasonApiV2ModerationGalleriesHiddenBulkReasonPostResponse: ...
```

### `client.moderation.bulk_unhide_galleries_api_v2_moderation_galleries_hidden_bulk_unhide_post`

`POST /api/v2/moderation/galleries/hidden/bulk/unhide`, operation reference `/paths/~1api~1v2~1moderation~1galleries~1hidden~1bulk~1unhide/post`, request body as `body=` only (`application/json`)

```python
def bulk_unhide_galleries_api_v2_moderation_galleries_hidden_bulk_unhide_post(
    *,
    body: schema.BulkGalleryIdsRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkUnhideGalleriesApiV2ModerationGalleriesHiddenBulkUnhidePostResponse: ...
```

### `client.moderation.get_gallery_mod_info_api_v2_moderation_galleries__gallery_id__get`

`GET /api/v2/moderation/galleries/{gallery_id}`, operation reference `/paths/~1api~1v2~1moderation~1galleries~1{gallery_id}/get`

```python
def get_gallery_mod_info_api_v2_moderation_galleries__gallery_id__get(
    *,
    gallery_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetGalleryModInfoApiV2ModerationGalleriesGalleryIdGetResponse: ...
```

### `client.moderation.hide_gallery_api_v2_moderation_galleries__gallery_id__hidden_put`

`PUT /api/v2/moderation/galleries/{gallery_id}/hidden`, operation reference `/paths/~1api~1v2~1moderation~1galleries~1{gallery_id}~1hidden/put`, request body as `body=` only (`application/json`)

```python
def hide_gallery_api_v2_moderation_galleries__gallery_id__hidden_put(
    *,
    gallery_id: int,
    body: schema.HideGalleryRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> HideGalleryApiV2ModerationGalleriesGalleryIdHiddenPutResponse: ...
```

### `client.moderation.unhide_gallery_api_v2_moderation_galleries__gallery_id__hidden_delete`

`DELETE /api/v2/moderation/galleries/{gallery_id}/hidden`, operation reference `/paths/~1api~1v2~1moderation~1galleries~1{gallery_id}~1hidden/delete`

```python
def unhide_gallery_api_v2_moderation_galleries__gallery_id__hidden_delete(
    *,
    gallery_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UnhideGalleryApiV2ModerationGalleriesGalleryIdHiddenDeleteResponse: ...
```

### `client.moderation.review_comment_flag_api_v2_comments_flags__flag_id__review_post`

`POST /api/v2/comments/flags/{flag_id}/review`, operation reference `/paths/~1api~1v2~1comments~1flags~1{flag_id}~1review/post`, request body as `body=` only (`application/json`)

```python
def review_comment_flag_api_v2_comments_flags__flag_id__review_post(
    *,
    flag_id: int,
    body: schema.ReviewFlagRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ReviewCommentFlagApiV2CommentsFlagsFlagIdReviewPostResponse: ...
```

### `client.moderation.get_pending_flags_api_v2_moderation_flags_get`

`GET /api/v2/moderation/flags`, operation reference `/paths/~1api~1v2~1moderation~1flags/get`

```python
def get_pending_flags_api_v2_moderation_flags_get(
    *,
    page: int = 1,
    per_page: int = 50,
    q: str | None | UNSET = UNSET,
    status: schema.GetPendingFlagsApiV2ModerationFlagsGetQueryStatusParameter | UNSET = UNSET,
    sort: schema.GetPendingFlagsApiV2ModerationFlagsGetQuerySortParameter | UNSET = UNSET,
    group_by_target: bool = False,
    type: schema.GetPendingFlagsApiV2ModerationFlagsGetQueryTypeParameter1 | None | UNSET = UNSET,
    category: schema.GetPendingFlagsApiV2ModerationFlagsGetQueryCategoryParameter1 | None | UNSET = UNSET,
    hide_shadowbanned: bool = True,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetPendingFlagsApiV2ModerationFlagsGetResponse: ...
```

### `client.moderation.review_user_flag_api_v2_users_flags__flag_id__review_post`

`POST /api/v2/users/flags/{flag_id}/review`, operation reference `/paths/~1api~1v2~1users~1flags~1{flag_id}~1review/post`, request body as `body=` only (`application/json`)

```python
def review_user_flag_api_v2_users_flags__flag_id__review_post(
    *,
    flag_id: int,
    body: schema.ReviewProfileFlagRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ReviewUserFlagApiV2UsersFlagsFlagIdReviewPostResponse: ...
```

### `client.moderation.review_taxonomy_comment_flag_api_v2_taxonomy_comments_flags__flag_id__review_post`

`POST /api/v2/taxonomy/comments/flags/{flag_id}/review`, operation reference `/paths/~1api~1v2~1taxonomy~1comments~1flags~1{flag_id}~1review/post`, request body as `body=` only (`application/json`)

```python
def review_taxonomy_comment_flag_api_v2_taxonomy_comments_flags__flag_id__review_post(
    *,
    flag_id: int,
    body: schema.ReviewFlagRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ReviewTaxonomyCommentFlagApiV2TaxonomyCommentsFlagsFlagIdReviewPostResponse: ...
```

### `client.moderation.get_pending_edits_api_v2_moderation_edits_get`

`GET /api/v2/moderation/edits`, operation reference `/paths/~1api~1v2~1moderation~1edits/get`

```python
def get_pending_edits_api_v2_moderation_edits_get(
    *,
    limit: int = 50,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetPendingEditsApiV2ModerationEditsGetResponse: ...
```

### `client.moderation.get_edit_api_v2_moderation_edits__edit_id__get`

`GET /api/v2/moderation/edits/{edit_id}`, operation reference `/paths/~1api~1v2~1moderation~1edits~1{edit_id}/get`

```python
def get_edit_api_v2_moderation_edits__edit_id__get(
    *,
    edit_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetEditApiV2ModerationEditsEditIdGetResponse: ...
```

### `client.moderation.vote_on_edit_api_v2_moderation_edits__edit_id__vote_post`

`POST /api/v2/moderation/edits/{edit_id}/vote`, operation reference `/paths/~1api~1v2~1moderation~1edits~1{edit_id}~1vote/post`, request body as `body=` only (`application/json`)

```python
def vote_on_edit_api_v2_moderation_edits__edit_id__vote_post(
    *,
    edit_id: int,
    body: schema.VoteRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> VoteOnEditApiV2ModerationEditsEditIdVotePostResponse: ...
```

### `client.moderation.apply_edit_api_v2_moderation_edits__edit_id__apply_post`

`POST /api/v2/moderation/edits/{edit_id}/apply`, operation reference `/paths/~1api~1v2~1moderation~1edits~1{edit_id}~1apply/post`

```python
def apply_edit_api_v2_moderation_edits__edit_id__apply_post(
    *,
    edit_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ApplyEditApiV2ModerationEditsEditIdApplyPostResponse: ...
```

### `client.moderation.reject_edit_api_v2_moderation_edits__edit_id__reject_post`

`POST /api/v2/moderation/edits/{edit_id}/reject`, operation reference `/paths/~1api~1v2~1moderation~1edits~1{edit_id}~1reject/post`

```python
def reject_edit_api_v2_moderation_edits__edit_id__reject_post(
    *,
    edit_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RejectEditApiV2ModerationEditsEditIdRejectPostResponse: ...
```

### `client.moderation.get_recent_comments_api_v2_moderation_comments_recent_get`

`GET /api/v2/moderation/comments/recent`, operation reference `/paths/~1api~1v2~1moderation~1comments~1recent/get`

```python
def get_recent_comments_api_v2_moderation_comments_recent_get(
    *,
    page: int = 1,
    per_page: int = 100,
    q: str | None | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetRecentCommentsApiV2ModerationCommentsRecentGetResponse: ...
```

### `client.moderation.get_spam_comments_api_v2_moderation_comments_spam_get`

`GET /api/v2/moderation/comments/spam`, operation reference `/paths/~1api~1v2~1moderation~1comments~1spam/get`

```python
def get_spam_comments_api_v2_moderation_comments_spam_get(
    *,
    page: int = 1,
    per_page: int = 100,
    q: str | None | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetSpamCommentsApiV2ModerationCommentsSpamGetResponse: ...
```

### `client.moderation.hide_comment_api_v2_moderation_comments__comment_id__hide_put`

`PUT /api/v2/moderation/comments/{comment_id}/hide`, operation reference `/paths/~1api~1v2~1moderation~1comments~1{comment_id}~1hide/put`

```python
def hide_comment_api_v2_moderation_comments__comment_id__hide_put(
    *,
    comment_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> HideCommentApiV2ModerationCommentsCommentIdHidePutResponse: ...
```

### `client.moderation.unhide_comment_api_v2_moderation_comments__comment_id__hide_delete`

`DELETE /api/v2/moderation/comments/{comment_id}/hide`, operation reference `/paths/~1api~1v2~1moderation~1comments~1{comment_id}~1hide/delete`

```python
def unhide_comment_api_v2_moderation_comments__comment_id__hide_delete(
    *,
    comment_id: int,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UnhideCommentApiV2ModerationCommentsCommentIdHideDeleteResponse: ...
```

### `client.moderation.shadowban_taxonomy_comment_author_api_v2_moderation_taxonomy_comments__comment_id__shadowban_put`

`PUT /api/v2/moderation/taxonomy/comments/{comment_id}/shadowban`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1comments~1{comment_id}~1shadowban/put`, request body as `body=` only (`application/json`)

```python
def shadowban_taxonomy_comment_author_api_v2_moderation_taxonomy_comments__comment_id__shadowban_put(
    *,
    comment_id: UUID,
    body: schema.ShadowbanTaxonomyCommentAuthorApiV2ModerationTaxonomyCommentsCommentIdShadowbanPutRequest | UNSET = UNSET,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ShadowbanTaxonomyCommentAuthorApiV2ModerationTaxonomyCommentsCommentIdShadowbanPutResponse: ...
```

### `client.moderation.hide_taxonomy_comment_api_v2_moderation_taxonomy_comments__comment_id__hide_put`

`PUT /api/v2/moderation/taxonomy/comments/{comment_id}/hide`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1comments~1{comment_id}~1hide/put`

```python
def hide_taxonomy_comment_api_v2_moderation_taxonomy_comments__comment_id__hide_put(
    *,
    comment_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> HideTaxonomyCommentApiV2ModerationTaxonomyCommentsCommentIdHidePutResponse: ...
```

### `client.moderation.unhide_taxonomy_comment_api_v2_moderation_taxonomy_comments__comment_id__hide_delete`

`DELETE /api/v2/moderation/taxonomy/comments/{comment_id}/hide`, operation reference `/paths/~1api~1v2~1moderation~1taxonomy~1comments~1{comment_id}~1hide/delete`

```python
def unhide_taxonomy_comment_api_v2_moderation_taxonomy_comments__comment_id__hide_delete(
    *,
    comment_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UnhideTaxonomyCommentApiV2ModerationTaxonomyCommentsCommentIdHideDeleteResponse: ...
```

### `client.moderation.bulk_hide_api_v2_moderation_bulk_hide_post`

`POST /api/v2/moderation/bulk/hide`, operation reference `/paths/~1api~1v2~1moderation~1bulk~1hide/post`, request body as `body=` only (`application/json`)

```python
def bulk_hide_api_v2_moderation_bulk_hide_post(
    *,
    body: schema.BulkHideApiV2ModerationBulkHidePostRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkHideApiV2ModerationBulkHidePostResponse: ...
```

### `client.moderation.bulk_unhide_api_v2_moderation_bulk_unhide_post`

`POST /api/v2/moderation/bulk/unhide`, operation reference `/paths/~1api~1v2~1moderation~1bulk~1unhide/post`, request body as `body=` only (`application/json`)

```python
def bulk_unhide_api_v2_moderation_bulk_unhide_post(
    *,
    body: schema.BulkUnhideApiV2ModerationBulkUnhidePostRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkUnhideApiV2ModerationBulkUnhidePostResponse: ...
```

### `client.moderation.bulk_hide_taxonomy_api_v2_moderation_bulk_taxonomy_hide_post`

`POST /api/v2/moderation/bulk/taxonomy/hide`, operation reference `/paths/~1api~1v2~1moderation~1bulk~1taxonomy~1hide/post`, request body as `body=` only (`application/json`)

```python
def bulk_hide_taxonomy_api_v2_moderation_bulk_taxonomy_hide_post(
    *,
    body: schema.BulkHideTaxonomyApiV2ModerationBulkTaxonomyHidePostRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkHideTaxonomyApiV2ModerationBulkTaxonomyHidePostResponse: ...
```

### `client.moderation.bulk_unhide_taxonomy_api_v2_moderation_bulk_taxonomy_unhide_post`

`POST /api/v2/moderation/bulk/taxonomy/unhide`, operation reference `/paths/~1api~1v2~1moderation~1bulk~1taxonomy~1unhide/post`, request body as `body=` only (`application/json`)

```python
def bulk_unhide_taxonomy_api_v2_moderation_bulk_taxonomy_unhide_post(
    *,
    body: schema.BulkUnhideTaxonomyApiV2ModerationBulkTaxonomyUnhidePostRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkUnhideTaxonomyApiV2ModerationBulkTaxonomyUnhidePostResponse: ...
```

### `client.moderation.bulk_shadowban_api_v2_moderation_bulk_shadowban_post`

`POST /api/v2/moderation/bulk/shadowban`, operation reference `/paths/~1api~1v2~1moderation~1bulk~1shadowban/post`, request body as `body=` only (`application/json`)

```python
def bulk_shadowban_api_v2_moderation_bulk_shadowban_post(
    *,
    body: schema.BulkShadowbanApiV2ModerationBulkShadowbanPostRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkShadowbanApiV2ModerationBulkShadowbanPostResponse: ...
```

### `client.moderation.bulk_unshadowban_api_v2_moderation_bulk_unshadowban_post`

`POST /api/v2/moderation/bulk/unshadowban`, operation reference `/paths/~1api~1v2~1moderation~1bulk~1unshadowban/post`, request body as `body=` only (`application/json`)

```python
def bulk_unshadowban_api_v2_moderation_bulk_unshadowban_post(
    *,
    body: schema.BulkUnshadowbanApiV2ModerationBulkUnshadowbanPostRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> BulkUnshadowbanApiV2ModerationBulkUnshadowbanPostResponse: ...
```

### `client.moderation.list_all_api_keys_api_v2_moderation_api_keys_get`

`GET /api/v2/moderation/api-keys`, operation reference `/paths/~1api~1v2~1moderation~1api-keys/get`

```python
def list_all_api_keys_api_v2_moderation_api_keys_get(
    *,
    page: int = 1,
    per_page: int = 50,
    sort: schema.ListAllApiKeysApiV2ModerationApiKeysGetQuerySortParameter | UNSET = UNSET,
    has_purpose: bool | None | UNSET = UNSET,
    q: str = "",
    key_id: str | None | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ListAllApiKeysApiV2ModerationApiKeysGetResponse: ...
```

### `client.moderation.revoke_api_key_admin_api_v2_moderation_api_keys__key_id__delete`

`DELETE /api/v2/moderation/api-keys/{key_id}`, operation reference `/paths/~1api~1v2~1moderation~1api-keys~1{key_id}/delete`

```python
def revoke_api_key_admin_api_v2_moderation_api_keys__key_id__delete(
    *,
    key_id: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RevokeApiKeyAdminApiV2ModerationApiKeysKeyIdDeleteResponse: ...
```

### `client.moderation.get_spam_config_api_v2_moderation_spam_config_get`

`GET /api/v2/moderation/spam/config`, operation reference `/paths/~1api~1v2~1moderation~1spam~1config/get`

```python
def get_spam_config_api_v2_moderation_spam_config_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetSpamConfigApiV2ModerationSpamConfigGetResponse: ...
```

### `client.moderation.update_spam_config_api_v2_moderation_spam_config__name__put`

`PUT /api/v2/moderation/spam/config/{name}`, operation reference `/paths/~1api~1v2~1moderation~1spam~1config~1{name}/put`, request body as `body=` only (`application/json`)

```python
def update_spam_config_api_v2_moderation_spam_config__name__put(
    *,
    name: str,
    body: schema.BodyUpdateSpamConfigApiV2ModerationSpamConfigNamePut,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UpdateSpamConfigApiV2ModerationSpamConfigNamePutResponse: ...
```

### `client.moderation.get_ads_overview_api_v2_moderation_ads_get`

`GET /api/v2/moderation/ads`, operation reference `/paths/~1api~1v2~1moderation~1ads/get`

```python
def get_ads_overview_api_v2_moderation_ads_get(
    *,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetAdsOverviewApiV2ModerationAdsGetResponse: ...
```

### `client.moderation.get_ads_audit_api_v2_moderation_ads_audit_get`

`GET /api/v2/moderation/ads/audit`, operation reference `/paths/~1api~1v2~1moderation~1ads~1audit/get`

```python
def get_ads_audit_api_v2_moderation_ads_audit_get(
    *,
    target: str | None | UNSET = UNSET,
    limit: int = 100,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetAdsAuditApiV2ModerationAdsAuditGetResponse: ...
```

### `client.moderation.create_ad_provider_api_v2_moderation_ads_providers_post`

`POST /api/v2/moderation/ads/providers`, operation reference `/paths/~1api~1v2~1moderation~1ads~1providers/post`, request body as `body=` only (`application/json`)

```python
def create_ad_provider_api_v2_moderation_ads_providers_post(
    *,
    body: schema.AdProviderCreate,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CreateAdProviderApiV2ModerationAdsProvidersPostResponse: ...
```

### `client.moderation.update_ad_provider_api_v2_moderation_ads_providers__provider_id__patch`

`PATCH /api/v2/moderation/ads/providers/{provider_id}`, operation reference `/paths/~1api~1v2~1moderation~1ads~1providers~1{provider_id}/patch`, request body as `body=` only (`application/json`)

```python
def update_ad_provider_api_v2_moderation_ads_providers__provider_id__patch(
    *,
    provider_id: UUID,
    body: schema.AdProviderUpdate,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UpdateAdProviderApiV2ModerationAdsProvidersProviderIdPatchResponse: ...
```

### `client.moderation.create_ad_creative_api_v2_moderation_ads_creatives_post`

`POST /api/v2/moderation/ads/creatives`, operation reference `/paths/~1api~1v2~1moderation~1ads~1creatives/post`, request body as `body=` only (`application/json`)

```python
def create_ad_creative_api_v2_moderation_ads_creatives_post(
    *,
    body: schema.AdCreativeCreate,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CreateAdCreativeApiV2ModerationAdsCreativesPostResponse: ...
```

### `client.moderation.update_ad_creative_api_v2_moderation_ads_creatives__creative_id__patch`

`PATCH /api/v2/moderation/ads/creatives/{creative_id}`, operation reference `/paths/~1api~1v2~1moderation~1ads~1creatives~1{creative_id}/patch`, request body as `body=` only (`application/json`)

```python
def update_ad_creative_api_v2_moderation_ads_creatives__creative_id__patch(
    *,
    creative_id: UUID,
    body: schema.AdCreativeUpdate,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UpdateAdCreativeApiV2ModerationAdsCreativesCreativeIdPatchResponse: ...
```

### `client.moderation.parse_ad_snippet_api_v2_moderation_ads_creatives_parse_post`

`POST /api/v2/moderation/ads/creatives/parse`, operation reference `/paths/~1api~1v2~1moderation~1ads~1creatives~1parse/post`, request body as `body=` only (`application/json`)

```python
def parse_ad_snippet_api_v2_moderation_ads_creatives_parse_post(
    *,
    body: schema.AdSnippetParseRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ParseAdSnippetApiV2ModerationAdsCreativesParsePostResponse: ...
```

### `client.moderation.create_ad_campaign_api_v2_moderation_ads_campaigns_post`

`POST /api/v2/moderation/ads/campaigns`, operation reference `/paths/~1api~1v2~1moderation~1ads~1campaigns/post`, request body as `body=` only (`application/json`)

```python
def create_ad_campaign_api_v2_moderation_ads_campaigns_post(
    *,
    body: schema.AdCampaignCreate,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> CreateAdCampaignApiV2ModerationAdsCampaignsPostResponse: ...
```

### `client.moderation.update_ad_campaign_api_v2_moderation_ads_campaigns__campaign_id__patch`

`PATCH /api/v2/moderation/ads/campaigns/{campaign_id}`, operation reference `/paths/~1api~1v2~1moderation~1ads~1campaigns~1{campaign_id}/patch`, request body as `body=` only (`application/json`)

```python
def update_ad_campaign_api_v2_moderation_ads_campaigns__campaign_id__patch(
    *,
    campaign_id: UUID,
    body: schema.AdCampaignUpdate,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> UpdateAdCampaignApiV2ModerationAdsCampaignsCampaignIdPatchResponse: ...
```

### `client.moderation.duplicate_ad_campaign_api_v2_moderation_ads_campaigns__campaign_id__duplicate_post`

`POST /api/v2/moderation/ads/campaigns/{campaign_id}/duplicate`, operation reference `/paths/~1api~1v2~1moderation~1ads~1campaigns~1{campaign_id}~1duplicate/post`

```python
def duplicate_ad_campaign_api_v2_moderation_ads_campaigns__campaign_id__duplicate_post(
    *,
    campaign_id: UUID,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> DuplicateAdCampaignApiV2ModerationAdsCampaignsCampaignIdDuplicatePostResponse: ...
```

### `client.moderation.replace_ad_slot_allocations_api_v2_moderation_ads_slots__slot__allocations_put`

`PUT /api/v2/moderation/ads/slots/{slot}/allocations`, operation reference `/paths/~1api~1v2~1moderation~1ads~1slots~1{slot}~1allocations/put`, request body as `body=` only (`application/json`)

```python
def replace_ad_slot_allocations_api_v2_moderation_ads_slots__slot__allocations_put(
    *,
    slot: str,
    body: schema.AdSlotAllocationsReplace,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> ReplaceAdSlotAllocationsApiV2ModerationAdsSlotsSlotAllocationsPutResponse: ...
```

### `client.zones.get_zones_api_v2_zones_get`

`GET /api/v2/zones`, operation reference `/paths/~1api~1v2~1zones/get`

```python
def get_zones_api_v2_zones_get(
    *,
    user_agent: str | UNSET = UNSET,
    cf_ipcountry: str = "",
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetZonesApiV2ZonesGetResponse: ...
```

### `client.zones.get_html_creative_api_v2_zones_creatives__creative_id___version__get`

`GET /api/v2/zones/creatives/{creative_id}/{version}`, operation reference `/paths/~1api~1v2~1zones~1creatives~1{creative_id}~1{version}/get`

```python
def get_html_creative_api_v2_zones_creatives__creative_id___version__get(
    *,
    creative_id: UUID,
    version: str,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetHtmlCreativeApiV2ZonesCreativesCreativeIdVersionGetResponse: ...
```

### `client.zones.get_popunder_inventory_api_v2_zones_i_get`

`GET /api/v2/zones/i`, operation reference `/paths/~1api~1v2~1zones~1i/get`

```python
def get_popunder_inventory_api_v2_zones_i_get(
    *,
    user_agent: str | UNSET = UNSET,
    cf_ipcountry: str = "",
    tor_session: str | None | UNSET = UNSET,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> GetPopunderInventoryApiV2ZonesIGetResponse: ...
```

### `client.zones.record_popunder_hit_api_v2_zones_h_post`

`POST /api/v2/zones/h`, operation reference `/paths/~1api~1v2~1zones~1h/post`, request body as `body=` only (`application/json`)

```python
def record_popunder_hit_api_v2_zones_h_post(
    *,
    user_agent: str | UNSET = UNSET,
    tor_session: str | None | UNSET = UNSET,
    body: schema.RecordPopunderRequest,
    media_type: Literal["application/json"] | None = None,
    response_media_type: Literal["application/json"] | None = None,
    options: RequestOptions | None = None,
) -> RecordPopunderHitApiV2ZonesHPostResponse: ...
```

### `client.zones.popunder_redirect_api_v2_zones_pu_get`

`GET /api/v2/zones/pu`, operation reference `/paths/~1api~1v2~1zones~1pu/get`

```python
def popunder_redirect_api_v2_zones_pu_get(
    *,
    name: str,
    out: str | None | UNSET = UNSET,
    user_agent: str | UNSET = UNSET,
    tor_session: str | None | UNSET = UNSET,
    response_media_type: Literal["application/json", "text/html"] | None = None,
    options: RequestOptions | None = None,
) -> PopunderRedirectApiV2ZonesPuGetResponse: ...
```

`resources/zones/_sync.py` also declares overloads of the method, which narrow its body or its result by the media types a call chooses.

## Dependencies

The package needs these distributions at run time:

- `httpx2>=2.13.0`
- `typing-extensions>=4.16`
- `pydantic>=2.14.0`

Add them to your project with the command each generation prints:

```console
uv add "httpx2>=2.13.0" "typing-extensions>=4.16" "pydantic>=2.14.0"
```

## Regenerating

Run the same generation again whenever the OpenAPI document changes; the `--check` option reports the files it would change without writing them.
Generation overwrites every generated file, restoring any you edited or deleted, and never deletes one: delete the modules of removed resources yourself, which `--check` lists as extra files and each generation warns about.
Each generation prints the `uv add` command that adds the runtime dependencies of the package to your project;
run it again when a new version of datamodel-code-generator changes them.

## Generation details

### Retries

The default is two retries, subject to operation safety, replayable input, delay, and the shared deadline.
The default status set is 408, 429, 500, 502, 503, and 504. Server retry delays are respected by default.
`retry=RetryOptions(respect_retry_after=False)` is an explicit application override that ignores those server hints;
give it deliberately to the client, a view, or a call. This package does not embed that override.

### Profile

| Setting | Value |
| --- | --- |
| `signature_style` | `explicit` |
| `body_arguments` | `body` |
| Model backend | `pydantic_v2.BaseModel` |
| Models | `nhentai_client.schema` |

### Selected operation contracts

These declarations come from the finalized operation selection and generation configuration. A key contract does
not guarantee exactly-once execution. An unsafe method needs a declared header and an active key to be replay-safe.
No vendor retry-header name is inferred. Security requirements preserve ordered OR
alternatives and their AND members; `[]` and `[{}]` remain distinct declared anonymous choices. Missing required
credentials fail before sending. `auth_challenge_less_401` is the explicit generation declaration at
`operations[].runtime.auth_challenge_less_401`; it is false by default and is not a client option.

```json
[
  {
    "operation": "default.api_root_api_v2_get",
    "method": "GET",
    "path": "/api/v2",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "default.get_pow_challenge_api_v2_pow_get",
    "method": "GET",
    "path": "/api/v2/pow",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "cdn.get_cdn_config_api_v2_cdn_get",
    "method": "GET",
    "path": "/api/v2/cdn",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "default.get_config_api_v2_config_get",
    "method": "GET",
    "path": "/api/v2/config",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "default.get_captcha_info_api_v2_captcha_get",
    "method": "GET",
    "path": "/api/v2/captcha",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.get_all_galleries_api_v2_galleries_get",
    "method": "GET",
    "path": "/api/v2/galleries",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.get_galleries_by_tag_api_v2_galleries_tagged_get",
    "method": "GET",
    "path": "/api/v2/galleries/tagged",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.get_popular_galleries_api_v2_galleries_popular_get",
    "method": "GET",
    "path": "/api/v2/galleries/popular",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.get_random_gallery_api_v2_galleries_random_get",
    "method": "GET",
    "path": "/api/v2/galleries/random",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.get_gallery_api_v2_galleries__gallery_id__get",
    "method": "GET",
    "path": "/api/v2/galleries/{gallery_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.get_related_galleries_api_v2_galleries__gallery_id__related_get",
    "method": "GET",
    "path": "/api/v2/galleries/{gallery_id}/related",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.check_favorite_api_v2_galleries__gallery_id__favorite_get",
    "method": "GET",
    "path": "/api/v2/galleries/{gallery_id}/favorite",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.add_to_favorites_api_v2_galleries__gallery_id__favorite_post",
    "method": "POST",
    "path": "/api/v2/galleries/{gallery_id}/favorite",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.remove_from_favorites_api_v2_galleries__gallery_id__favorite_delete",
    "method": "DELETE",
    "path": "/api/v2/galleries/{gallery_id}/favorite",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.submit_gallery_edit_api_v2_galleries__gallery_id__edit_post",
    "method": "POST",
    "path": "/api/v2/galleries/{gallery_id}/edit",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.list_gallery_suggestions_api_v2_galleries__gallery_id__suggestions_get",
    "method": "GET",
    "path": "/api/v2/galleries/{gallery_id}/suggestions",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.create_suggestion_api_v2_galleries__gallery_id__suggestions_post",
    "method": "POST",
    "path": "/api/v2/galleries/{gallery_id}/suggestions",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.list_gts_backlog_api_v2_gts_backlog_get",
    "method": "GET",
    "path": "/api/v2/gts/backlog",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.list_new_tag_index_api_v2_gts_new_tags_get",
    "method": "GET",
    "path": "/api/v2/gts/new-tags",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.vote_on_suggestion_api_v2_galleries__gallery_id__suggestions__suggestion_id__vote_post",
    "method": "POST",
    "path": "/api/v2/galleries/{gallery_id}/suggestions/{suggestion_id}/vote",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.withdraw_suggestion_api_v2_galleries__gallery_id__suggestions__suggestion_id__delete",
    "method": "DELETE",
    "path": "/api/v2/galleries/{gallery_id}/suggestions/{suggestion_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.list_pending_suggestions_api_v2_moderation_gts_get",
    "method": "GET",
    "path": "/api/v2/moderation/gts",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.accept_suggestion_api_v2_moderation_gts__suggestion_id__accept_post",
    "method": "POST",
    "path": "/api/v2/moderation/gts/{suggestion_id}/accept",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.reject_suggestion_api_v2_moderation_gts__suggestion_id__reject_post",
    "method": "POST",
    "path": "/api/v2/moderation/gts/{suggestion_id}/reject",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.revert_suggestion_api_v2_moderation_gts__suggestion_id__revert_post",
    "method": "POST",
    "path": "/api/v2/moderation/gts/{suggestion_id}/revert",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "gts.moderation_create_tag_api_v2_moderation_tags_post",
    "method": "POST",
    "path": "/api/v2/moderation/tags",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "galleries.issue_download_url_api_v2_galleries__gallery_id__download_post",
    "method": "POST",
    "path": "/api/v2/galleries/{gallery_id}/download",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "tags.get_tags_by_ids_api_v2_tags_ids_get",
    "method": "GET",
    "path": "/api/v2/tags/ids",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "tags.search_tags_api_v2_tags_search_post",
    "method": "POST",
    "path": "/api/v2/tags/search",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "tags.get_tags_by_type_api_v2_tags__tag_type__get",
    "method": "GET",
    "path": "/api/v2/tags/{tag_type}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "tags.get_tag_by_slug_api_v2_tags__tag_type___slug__get",
    "method": "GET",
    "path": "/api/v2/tags/{tag_type}/{slug}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.taxonomy_link_services_api_v2_taxonomy_link_services_get",
    "method": "GET",
    "path": "/api/v2/taxonomy/link-services",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.list_taxonomy_suggestions_api_v2_taxonomy_get",
    "method": "GET",
    "path": "/api/v2/taxonomy",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.create_taxonomy_suggestion_api_v2_taxonomy_post",
    "method": "POST",
    "path": "/api/v2/taxonomy",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.get_taxonomy_suggestion_stats_api_v2_taxonomy_stats_get",
    "method": "GET",
    "path": "/api/v2/taxonomy/stats",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.list_resolved_taxonomy_suggestions_api_v2_taxonomy_resolved_get",
    "method": "GET",
    "path": "/api/v2/taxonomy/resolved",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.get_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__get",
    "method": "GET",
    "path": "/api/v2/taxonomy/{suggestion_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.remove_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__delete",
    "method": "DELETE",
    "path": "/api/v2/taxonomy/{suggestion_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.edit_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__patch",
    "method": "PATCH",
    "path": "/api/v2/taxonomy/{suggestion_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.list_taxonomy_comments_api_v2_taxonomy__suggestion_id__comments_get",
    "method": "GET",
    "path": "/api/v2/taxonomy/{suggestion_id}/comments",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.create_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments_post",
    "method": "POST",
    "path": "/api/v2/taxonomy/{suggestion_id}/comments",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.delete_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments__comment_id__delete",
    "method": "DELETE",
    "path": "/api/v2/taxonomy/{suggestion_id}/comments/{comment_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.list_taxonomy_examples_api_v2_taxonomy__suggestion_id__examples_get",
    "method": "GET",
    "path": "/api/v2/taxonomy/{suggestion_id}/examples",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.add_taxonomy_example_api_v2_taxonomy__suggestion_id__examples_post",
    "method": "POST",
    "path": "/api/v2/taxonomy/{suggestion_id}/examples",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.remove_taxonomy_example_api_v2_taxonomy__suggestion_id__examples__gallery_id__delete",
    "method": "DELETE",
    "path": "/api/v2/taxonomy/{suggestion_id}/examples/{gallery_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.remove_tag_link_api_v2_moderation_tags__tag_id__links__link_id__delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/tags/{tag_id}/links/{link_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.flag_taxonomy_comment_api_v2_taxonomy__suggestion_id__comments__comment_id__flag_post",
    "method": "POST",
    "path": "/api/v2/taxonomy/{suggestion_id}/comments/{comment_id}/flag",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.vote_on_taxonomy_suggestion_api_v2_taxonomy__suggestion_id__vote_post",
    "method": "POST",
    "path": "/api/v2/taxonomy/{suggestion_id}/vote",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.list_taxonomy_edits_api_v2_taxonomy__suggestion_id__edits_get",
    "method": "GET",
    "path": "/api/v2/taxonomy/{suggestion_id}/edits",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.accept_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__accept_post",
    "method": "POST",
    "path": "/api/v2/moderation/taxonomy/{suggestion_id}/accept",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.delete_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/taxonomy/{suggestion_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.reject_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__reject_post",
    "method": "POST",
    "path": "/api/v2/moderation/taxonomy/{suggestion_id}/reject",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.review_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__review_post",
    "method": "POST",
    "path": "/api/v2/moderation/taxonomy/{suggestion_id}/review",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.unreview_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__review_delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/taxonomy/{suggestion_id}/review",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "taxonomy.lock_taxonomy_suggestion_api_v2_moderation_taxonomy__suggestion_id__lock_put",
    "method": "PUT",
    "path": "/api/v2/moderation/taxonomy/{suggestion_id}/lock",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "comments.get_gallery_comments_api_v2_galleries__gallery_id__comments_get",
    "method": "GET",
    "path": "/api/v2/galleries/{gallery_id}/comments",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "comments.create_comment_api_v2_galleries__gallery_id__comments_post",
    "method": "POST",
    "path": "/api/v2/galleries/{gallery_id}/comments",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "comments.get_gallery_comment_count_api_v2_galleries__gallery_id__comments_count_get",
    "method": "GET",
    "path": "/api/v2/galleries/{gallery_id}/comments/count",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "comments.delete_comment_api_v2_comments__comment_id__delete",
    "method": "DELETE",
    "path": "/api/v2/comments/{comment_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "comments.flag_comment_api_v2_comments__comment_id__flag_post",
    "method": "POST",
    "path": "/api/v2/comments/{comment_id}/flag",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "search.search_galleries_api_v2_search_get",
    "method": "GET",
    "path": "/api/v2/search",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "user.get_me_api_v2_user_get",
    "method": "GET",
    "path": "/api/v2/user",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "user.update_profile_api_v2_user_put",
    "method": "PUT",
    "path": "/api/v2/user",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "user.delete_account_api_v2_user_delete",
    "method": "DELETE",
    "path": "/api/v2/user",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "user.upload_avatar_api_v2_user_avatar_post",
    "method": "POST",
    "path": "/api/v2/user/avatar",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "user.list_api_keys_api_v2_user_keys_get",
    "method": "GET",
    "path": "/api/v2/user/keys",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "user.create_api_key_api_v2_user_keys_post",
    "method": "POST",
    "path": "/api/v2/user/keys",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "user.revoke_api_key_api_v2_user_keys__key_id__delete",
    "method": "DELETE",
    "path": "/api/v2/user/keys/{key_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "favorites.get_favorites_api_v2_favorites_get",
    "method": "GET",
    "path": "/api/v2/favorites",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "favorites.get_random_favorite_api_v2_favorites_random_get",
    "method": "GET",
    "path": "/api/v2/favorites/random",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "blacklist.get_blacklist_api_v2_blacklist_get",
    "method": "GET",
    "path": "/api/v2/blacklist",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "blacklist.update_blacklist_api_v2_blacklist_post",
    "method": "POST",
    "path": "/api/v2/blacklist",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "blacklist.get_blacklist_ids_api_v2_blacklist_ids_get",
    "method": "GET",
    "path": "/api/v2/blacklist/ids",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "users.get_user_profile_api_v2_users__user_id___slug__get",
    "method": "GET",
    "path": "/api/v2/users/{user_id}/{slug}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      },
      {
        "API Key": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "users.flag_user_api_v2_users__user_id__flag_post",
    "method": "POST",
    "path": "/api/v2/users/{user_id}/flag",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.login_api_v2_auth_login_post",
    "method": "POST",
    "path": "/api/v2/auth/login",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.register_api_v2_auth_register_post",
    "method": "POST",
    "path": "/api/v2/auth/register",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.refresh_api_v2_auth_refresh_post",
    "method": "POST",
    "path": "/api/v2/auth/refresh",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.logout_api_v2_auth_logout_post",
    "method": "POST",
    "path": "/api/v2/auth/logout",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.logout_all_api_v2_auth_logout_all_post",
    "method": "POST",
    "path": "/api/v2/auth/logout/all",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.get_sessions_api_v2_auth_sessions_get",
    "method": "GET",
    "path": "/api/v2/auth/sessions",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.revoke_session_api_v2_auth_sessions__session_id__delete",
    "method": "DELETE",
    "path": "/api/v2/auth/sessions/{session_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.request_password_reset_api_v2_auth_reset_post",
    "method": "POST",
    "path": "/api/v2/auth/reset",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "auth.confirm_password_reset_api_v2_auth_reset_confirm_post",
    "method": "POST",
    "path": "/api/v2/auth/reset/confirm",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.lookup_ip_api_v2_moderation_ip__ip__get",
    "method": "GET",
    "path": "/api/v2/moderation/ip/{ip}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.search_users_api_v2_moderation_users_get",
    "method": "GET",
    "path": "/api/v2/moderation/users",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_user_mod_info_api_v2_moderation_users__user_id__get",
    "method": "GET",
    "path": "/api/v2/moderation/users/{user_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.delete_user_api_v2_moderation_users__user_id__delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/users/{user_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_roles_catalog_api_v2_moderation_roles_get",
    "method": "GET",
    "path": "/api/v2/moderation/roles",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.set_user_roles_api_v2_moderation_users__user_id__roles_put",
    "method": "PUT",
    "path": "/api/v2/moderation/users/{user_id}/roles",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.shadowban_user_api_v2_moderation_users__user_id__shadowban_put",
    "method": "PUT",
    "path": "/api/v2/moderation/users/{user_id}/shadowban",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.unshadowban_user_api_v2_moderation_users__user_id__shadowban_delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/users/{user_id}/shadowban",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.list_user_moderation_events_api_v2_moderation_users__user_id__events_get",
    "method": "GET",
    "path": "/api/v2/moderation/users/{user_id}/events",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.list_moderation_events_api_v2_moderation_events_get",
    "method": "GET",
    "path": "/api/v2/moderation/events",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.admin_clear_about_api_v2_moderation_users__user_id__about_delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/users/{user_id}/about",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.admin_reset_avatar_api_v2_moderation_users__user_id__avatar_delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/users/{user_id}/avatar",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.admin_set_username_api_v2_moderation_users__user_id__username_put",
    "method": "PUT",
    "path": "/api/v2/moderation/users/{user_id}/username",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.admin_set_password_api_v2_moderation_users__user_id__password_put",
    "method": "PUT",
    "path": "/api/v2/moderation/users/{user_id}/password",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.admin_send_password_reset_api_v2_moderation_users__user_id__password_reset_post",
    "method": "POST",
    "path": "/api/v2/moderation/users/{user_id}/password-reset",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.list_hidden_galleries_api_v2_moderation_galleries_hidden_get",
    "method": "GET",
    "path": "/api/v2/moderation/galleries/hidden",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_hide_check_api_v2_moderation_galleries_hidden_bulk_check_post",
    "method": "POST",
    "path": "/api/v2/moderation/galleries/hidden/bulk/check",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_hide_galleries_api_v2_moderation_galleries_hidden_bulk_hide_post",
    "method": "POST",
    "path": "/api/v2/moderation/galleries/hidden/bulk/hide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_set_hidden_reason_api_v2_moderation_galleries_hidden_bulk_reason_post",
    "method": "POST",
    "path": "/api/v2/moderation/galleries/hidden/bulk/reason",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_unhide_galleries_api_v2_moderation_galleries_hidden_bulk_unhide_post",
    "method": "POST",
    "path": "/api/v2/moderation/galleries/hidden/bulk/unhide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_gallery_mod_info_api_v2_moderation_galleries__gallery_id__get",
    "method": "GET",
    "path": "/api/v2/moderation/galleries/{gallery_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.hide_gallery_api_v2_moderation_galleries__gallery_id__hidden_put",
    "method": "PUT",
    "path": "/api/v2/moderation/galleries/{gallery_id}/hidden",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.unhide_gallery_api_v2_moderation_galleries__gallery_id__hidden_delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/galleries/{gallery_id}/hidden",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.review_comment_flag_api_v2_comments_flags__flag_id__review_post",
    "method": "POST",
    "path": "/api/v2/comments/flags/{flag_id}/review",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_pending_flags_api_v2_moderation_flags_get",
    "method": "GET",
    "path": "/api/v2/moderation/flags",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.review_user_flag_api_v2_users_flags__flag_id__review_post",
    "method": "POST",
    "path": "/api/v2/users/flags/{flag_id}/review",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.review_taxonomy_comment_flag_api_v2_taxonomy_comments_flags__flag_id__review_post",
    "method": "POST",
    "path": "/api/v2/taxonomy/comments/flags/{flag_id}/review",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_pending_edits_api_v2_moderation_edits_get",
    "method": "GET",
    "path": "/api/v2/moderation/edits",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_edit_api_v2_moderation_edits__edit_id__get",
    "method": "GET",
    "path": "/api/v2/moderation/edits/{edit_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.vote_on_edit_api_v2_moderation_edits__edit_id__vote_post",
    "method": "POST",
    "path": "/api/v2/moderation/edits/{edit_id}/vote",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.apply_edit_api_v2_moderation_edits__edit_id__apply_post",
    "method": "POST",
    "path": "/api/v2/moderation/edits/{edit_id}/apply",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.reject_edit_api_v2_moderation_edits__edit_id__reject_post",
    "method": "POST",
    "path": "/api/v2/moderation/edits/{edit_id}/reject",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_recent_comments_api_v2_moderation_comments_recent_get",
    "method": "GET",
    "path": "/api/v2/moderation/comments/recent",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_spam_comments_api_v2_moderation_comments_spam_get",
    "method": "GET",
    "path": "/api/v2/moderation/comments/spam",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.hide_comment_api_v2_moderation_comments__comment_id__hide_put",
    "method": "PUT",
    "path": "/api/v2/moderation/comments/{comment_id}/hide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.unhide_comment_api_v2_moderation_comments__comment_id__hide_delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/comments/{comment_id}/hide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.shadowban_taxonomy_comment_author_api_v2_moderation_taxonomy_comments__comment_id__shadowban_put",
    "method": "PUT",
    "path": "/api/v2/moderation/taxonomy/comments/{comment_id}/shadowban",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.hide_taxonomy_comment_api_v2_moderation_taxonomy_comments__comment_id__hide_put",
    "method": "PUT",
    "path": "/api/v2/moderation/taxonomy/comments/{comment_id}/hide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.unhide_taxonomy_comment_api_v2_moderation_taxonomy_comments__comment_id__hide_delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/taxonomy/comments/{comment_id}/hide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_hide_api_v2_moderation_bulk_hide_post",
    "method": "POST",
    "path": "/api/v2/moderation/bulk/hide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_unhide_api_v2_moderation_bulk_unhide_post",
    "method": "POST",
    "path": "/api/v2/moderation/bulk/unhide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_hide_taxonomy_api_v2_moderation_bulk_taxonomy_hide_post",
    "method": "POST",
    "path": "/api/v2/moderation/bulk/taxonomy/hide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_unhide_taxonomy_api_v2_moderation_bulk_taxonomy_unhide_post",
    "method": "POST",
    "path": "/api/v2/moderation/bulk/taxonomy/unhide",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_shadowban_api_v2_moderation_bulk_shadowban_post",
    "method": "POST",
    "path": "/api/v2/moderation/bulk/shadowban",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.bulk_unshadowban_api_v2_moderation_bulk_unshadowban_post",
    "method": "POST",
    "path": "/api/v2/moderation/bulk/unshadowban",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.list_all_api_keys_api_v2_moderation_api_keys_get",
    "method": "GET",
    "path": "/api/v2/moderation/api-keys",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.revoke_api_key_admin_api_v2_moderation_api_keys__key_id__delete",
    "method": "DELETE",
    "path": "/api/v2/moderation/api-keys/{key_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_spam_config_api_v2_moderation_spam_config_get",
    "method": "GET",
    "path": "/api/v2/moderation/spam/config",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.update_spam_config_api_v2_moderation_spam_config__name__put",
    "method": "PUT",
    "path": "/api/v2/moderation/spam/config/{name}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_ads_overview_api_v2_moderation_ads_get",
    "method": "GET",
    "path": "/api/v2/moderation/ads",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.get_ads_audit_api_v2_moderation_ads_audit_get",
    "method": "GET",
    "path": "/api/v2/moderation/ads/audit",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.create_ad_provider_api_v2_moderation_ads_providers_post",
    "method": "POST",
    "path": "/api/v2/moderation/ads/providers",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.update_ad_provider_api_v2_moderation_ads_providers__provider_id__patch",
    "method": "PATCH",
    "path": "/api/v2/moderation/ads/providers/{provider_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.create_ad_creative_api_v2_moderation_ads_creatives_post",
    "method": "POST",
    "path": "/api/v2/moderation/ads/creatives",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.update_ad_creative_api_v2_moderation_ads_creatives__creative_id__patch",
    "method": "PATCH",
    "path": "/api/v2/moderation/ads/creatives/{creative_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.parse_ad_snippet_api_v2_moderation_ads_creatives_parse_post",
    "method": "POST",
    "path": "/api/v2/moderation/ads/creatives/parse",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.create_ad_campaign_api_v2_moderation_ads_campaigns_post",
    "method": "POST",
    "path": "/api/v2/moderation/ads/campaigns",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.update_ad_campaign_api_v2_moderation_ads_campaigns__campaign_id__patch",
    "method": "PATCH",
    "path": "/api/v2/moderation/ads/campaigns/{campaign_id}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.duplicate_ad_campaign_api_v2_moderation_ads_campaigns__campaign_id__duplicate_post",
    "method": "POST",
    "path": "/api/v2/moderation/ads/campaigns/{campaign_id}/duplicate",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "moderation.replace_ad_slot_allocations_api_v2_moderation_ads_slots__slot__allocations_put",
    "method": "PUT",
    "path": "/api/v2/moderation/ads/slots/{slot}/allocations",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": [
      {
        "User Token": []
      }
    ],
    "auth_challenge_less_401": false
  },
  {
    "operation": "zones.get_zones_api_v2_zones_get",
    "method": "GET",
    "path": "/api/v2/zones",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "zones.get_html_creative_api_v2_zones_creatives__creative_id___version__get",
    "method": "GET",
    "path": "/api/v2/zones/creatives/{creative_id}/{version}",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "zones.get_popunder_inventory_api_v2_zones_i_get",
    "method": "GET",
    "path": "/api/v2/zones/i",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "zones.record_popunder_hit_api_v2_zones_h_post",
    "method": "POST",
    "path": "/api/v2/zones/h",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  },
  {
    "operation": "zones.popunder_redirect_api_v2_zones_pu_get",
    "method": "GET",
    "path": "/api/v2/zones/pu",
    "retry_safety": "method_default",
    "idempotency": null,
    "retry_after_ms_header": null,
    "should_retry_header": null,
    "security": null,
    "auth_challenge_less_401": false
  }
]
```

### Capabilities

| Capability | Declared |
| --- | --- |
| Security | `api_key` |
| Helpers | none |

The package copies the runtime modules its capabilities and model backend need:

- `_runtime`: `__init__.py`
- `_runtime/client`: `__init__.py`, `auth.py`, `bodies.py`, `body_sources.py`, `client.py`, `content.py`, `errors.py`, `logical.py`, `media.py`, `multipart.py`, `native.py`, `operations.py`, `options.py`, `parts.py`, `paths.py`, `positions.py`, `raw.py`, `responses.py`, `retry.py`, `security.py`, `timing.py`, `urls.py`
- `_runtime/model_codecs`: `__init__.py`, `errors.py`, `media.py`, `parameters.py`, `pydantic_adapters.py`, `pydantic_models.py`, `shared.py`, `unset.py`
