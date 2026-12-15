---
title: "Objects"
description: "Fields and types of the objects the HikerAPI endpoints return: User, Media, Story, Highlight, Comment, Location, Track and more."
---

# Objects

The typed objects of the API, taken from its OpenAPI spec. The v1 endpoints return them as they are listed here. The v2, GraphQL and a2 endpoints return Instagram's own JSON, which has no fixed schema: use the example response of the endpoint as the guide.

A field that is not marked *always* can be missing, and a type ending in *or null* can be empty: check before you use it.

| Object | Fields | Returned by |
|--------|--------|-------------|
| [`About`](#about) | 5 | 2 endpoints |
| [`Balance`](#balance) | 4 | 1 endpoint |
| [`Comment`](#comment) | 8 | inside other objects |
| [`Guide`](#guide) | 5 | 1 endpoint |
| [`Hashtag`](#hashtag) | 5 | 3 endpoints |
| [`Highlight`](#highlight) | 11 | 3 endpoints |
| [`Location`](#location) | 13 | 2 endpoints |
| [`Media`](#media) | 31 | 10 endpoints |
| [`MediaOembed`](#mediaoembed) | 15 | 1 endpoint |
| [`PageResponse`](#pageresponse) | 2 | 22 endpoints |
| [`ReelOwner`](#reelowner) | 3 | inside other objects |
| [`Resource`](#resource) | 12 | inside other objects |
| [`Share`](#share) | 2 | 1 endpoint |
| [`ShopCollection`](#shopcollection) | 4 | inside other objects |
| [`ShopInfo`](#shopinfo) | 7 | 1 endpoint |
| [`ShopProduct`](#shopproduct) | 15 | 1 endpoint |
| [`ShopStorefront`](#shopstorefront) | 5 | 1 endpoint |
| [`Story`](#story) | 17 | 4 endpoints |
| [`StoryHashtag`](#storyhashtag) | 5 | inside other objects |
| [`StoryLink`](#storylink) | 7 | inside other objects |
| [`StoryLocation`](#storylocation) | 5 | inside other objects |
| [`StoryMedia`](#storymedia) | 14 | inside other objects |
| [`StoryMention`](#storymention) | 5 | inside other objects |
| [`StorySticker`](#storysticker) | 10 | inside other objects |
| [`StoryStickerLink`](#storystickerlink) | 4 | inside other objects |
| [`Track`](#track) | 20 | 1 endpoint |
| [`User`](#user) | 30 | 3 endpoints |
| [`UserReel`](#userreel) | 6 | inside other objects |
| [`UserShort`](#usershort) | 10 | 9 endpoints |
| [`UserShortWithReel`](#usershortwithreel) | 11 | 1 endpoint |
| [`Usertag`](#usertag) | 3 | inside other objects |

## About { #about }

Returned by [`/v1/user/about`](v1/user.md#get-v1userabout), [`/gql/user/about`](gql/index.md#get-gqluserabout).

| Field | Type | Description |
|-------|------|-------------|
| `username` | string or null |  |
| `is_verified` | boolean or null |  |
| `country` | string or null |  |
| `date` | string or null |  |
| `former_usernames` | string or null |  |

## Balance { #balance }

Returned by [`/sys/balance`](system.md#get-sysbalance).

| Field | Type | Description |
|-------|------|-------------|
| `requests` | integer | *Always present.* How many requests are **left** on the account — not the number you have already made. Real time: every call is deducted the moment it arrives, and calls we do not bill (429, 5xx, service unavailable) are refunded to the counter right away. |
| `rate` | integer | *Always present.* Rate limit of your account, requests per second. |
| `currency` | string | *Always present.* Currency of `amount`. |
| `amount` | number | *Always present.* Money left on the account. **Updated once per hour**: usage is charged in whole hours, a few minutes after the hour closes, so between two charges this value does not move while you keep spending. Top-ups are applied within seconds. Reported as `0.0` once `requests` reaches 0. |

## Comment { #comment }

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string | *Always present.* |
| `text` | string | *Always present.* |
| `user` | [`UserShort`](#usershort) | *Always present.* |
| `created_at_utc` | string (date-time) | *Always present.* |
| `content_type` | string | *Always present.* |
| `status` | string | *Always present.* |
| `has_liked` | boolean or null |  |
| `like_count` | integer or null |  |

## Guide { #guide }

Returned by [`/v1/location/guides`](v1/locations.md#get-v1locationguides).

| Field | Type | Description |
|-------|------|-------------|
| `id` | string or null |  |
| `title` | string or null |  |
| `description` | string | *Always present.* |
| `cover_media` | [`Media`](#media) | *Always present.* |
| `feedback_item` | object or null |  |

## Hashtag { #hashtag }

Returned by [`/v1/search/hashtags`](v1/search.md#get-v1searchhashtags), [`/v1/fbsearch/topsearch/hashtags`](v1/search.md#get-v1fbsearchtopsearchhashtags), [`/v1/hashtag/by/name`](v1/hashtags.md#get-v1hashtagbyname).

| Field | Type | Description |
|-------|------|-------------|
| `id` | string or null |  |
| `name` | string | *Always present.* |
| `media_count` | integer or null |  |
| `allow_following` | boolean or null |  |
| `profile_pic_url` | string or null |  |

## Highlight { #highlight }

Returned by [`/v1/user/highlights`](v1/highlights.md#get-v1userhighlights), [`/v1/user/highlights/by/username`](v1/highlights.md#get-v1userhighlightsbyusername), [`/v1/highlight/by/url`](v1/highlights.md#get-v1highlightbyurl).

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string | *Always present.* |
| `id` | string | *Always present.* |
| `latest_reel_media` | integer or null |  |
| `cover_media` | object or null |  |
| `user` | [`UserShort`](#usershort) | *Always present.* |
| `title` | string | *Always present.* |
| `created_at` | string (date-time) | *Always present.* |
| `is_pinned_highlight` | boolean | *Always present.* |
| `media_count` | integer | *Always present.* |
| `media_ids` | array of integer |  |
| `items` | array of [`Story`](#story) |  |

## Location { #location }

Returned by [`/v1/location/search`](v1/locations.md#get-v1locationsearch), [`/v1/location/by/id`](v1/locations.md#get-v1locationbyid).

| Field | Type | Description |
|-------|------|-------------|
| `pk` | integer or null |  |
| `name` | string | *Always present.* |
| `phone` | string or null |  |
| `website` | string or null |  |
| `category` | string or null |  |
| `hours` | object or null |  |
| `address` | string or null |  |
| `city` | string or null |  |
| `zip` | string or null |  |
| `lng` | number or null |  |
| `lat` | number or null |  |
| `external_id` | string or null |  |
| `external_id_source` | string or null |  |

## Media { #media }

Returned by [`/v1/user/clips/chunk`](v1/user.md#get-v1userclipschunk), [`/v1/user/medias/pinned`](v1/user.md#get-v1usermediaspinned), [`/v1/user/tag/medias/chunk`](v1/user.md#get-v1usertagmediaschunk), [`/v1/media/by/url`](v1/media.md#get-v1mediabyurl), [`/v1/media/by/code`](v1/media.md#get-v1mediabycode), [`/v1/media/by/id`](v1/media.md#get-v1mediabyid), [`/v1/location/medias/recent/chunk`](v1/locations.md#get-v1locationmediasrecentchunk), [`/v1/location/medias/recent`](v1/locations.md#get-v1locationmediasrecent), [`/v1/location/medias/top`](v1/locations.md#get-v1locationmediastop), [`/v1/location/medias/top/chunk`](v1/locations.md#get-v1locationmediastopchunk).

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string | *Always present.* |
| `id` | string | *Always present.* |
| `code` | string | *Always present.* |
| `taken_at` | string (date-time) | *Always present.* |
| `taken_at_ts` | integer | *Always present.* |
| `media_type` | integer | *Always present.* |
| `product_type` | string or null |  |
| `thumbnail_url` | string or null |  |
| `location` | [`Location`](#location) or null |  |
| `user` | [`UserShort`](#usershort) | *Always present.* |
| `comment_count` | integer or null |  |
| `comments_disabled` | boolean or null |  |
| `like_count` | integer | *Always present.* |
| `play_count` | integer or null |  |
| `has_liked` | boolean or null |  |
| `caption_text` | string | *Always present.* |
| `accessibility_caption` | string or null |  |
| `usertags` | array of [`Usertag`](#usertag) | *Always present.* |
| `sponsor_tags` | array of [`UserShort`](#usershort) or null |  |
| `video_url` | string or null |  |
| `view_count` | integer or null |  |
| `video_duration` | number or null |  |
| `title` | string or null |  |
| `resources` | array of [`Resource`](#resource) |  |
| `image_versions` | array of object |  |
| `video_versions` | array of object |  |
| `clips_metadata` | object |  |
| `video_dash_manifest` | string or null |  |
| `like_and_view_counts_disabled` | boolean or null |  |
| `coauthor_producers` | array or null |  |
| `is_paid_partnership` | boolean or null |  |

## MediaOembed { #mediaoembed }

Returned by [`/v1/media/oembed`](v1/media.md#get-v1mediaoembed).

| Field | Type | Description |
|-------|------|-------------|
| `title` | string | *Always present.* |
| `author_name` | string | *Always present.* |
| `author_url` | string | *Always present.* |
| `author_id` | string | *Always present.* |
| `media_id` | string | *Always present.* |
| `provider_name` | string | *Always present.* |
| `provider_url` | string | *Always present.* |
| `type` | string | *Always present.* |
| `width` | integer or null |  |
| `height` | integer or null |  |
| `html` | string | *Always present.* |
| `thumbnail_url` | string | *Always present.* |
| `thumbnail_width` | integer | *Always present.* |
| `thumbnail_height` | integer | *Always present.* |
| `can_view` | boolean or null |  |

## PageResponse { #pageresponse }

Returned by [`/v2/media/comments`](v2/media.md#get-v2mediacomments), [`/v2/user/following`](v2/user.md#get-v2userfollowing), [`/v2/user/clips`](v2/user.md#get-v2userclips), [`/v2/user/tag/medias`](v2/user.md#get-v2usertagmedias), [`/v2/user/highlights`](v2/user.md#get-v2userhighlights), [`/v2/user/highlights/by/username`](v2/user.md#get-v2userhighlightsbyusername), [`/g2/user/followers`](gql/index.md#get-g2userfollowers), [`/g2/user/following`](gql/index.md#get-g2userfollowing), [`/g2/user/clips`](gql/index.md#get-g2userclips), [`/g2/user/followers/search`](gql/index.md#get-g2userfollowerssearch), [`/g2/user/following/search`](gql/index.md#get-g2userfollowingsearch), [`/g2/user/medias`](gql/index.md#get-g2usermedias), [`/g2/user/posts`](gql/index.md#get-g2userposts), [`/g2/user/reposts`](gql/index.md#get-g2userreposts), [`/g2/user/tagged`](gql/index.md#get-g2usertagged), [`/gql/user/highlights`](gql/index.md#get-gqluserhighlights), [`/v2/media/comment/offensive`](v2/media.md#get-v2mediacommentoffensive), [`/g2/media/comments`](gql/index.md#get-g2mediacomments), [`/g2/hashtag/medias`](gql/index.md#get-g2hashtagmedias), [`/v2/track/by/id`](v2/track.md#get-v2trackbyid), [`/v2/track/stream/by/id`](v2/track.md#get-v2trackstreambyid), [`/v2/track/by/canonical/id`](v2/track.md#get-v2trackbycanonicalid).

| Field | Type | Description |
|-------|------|-------------|
| `response` | object | *Always present.* Raw Instagram API response dict. Structure varies by endpoint. |
| `next_page_id` | string or null | *Always present.* Cursor for the next page. Pass as page_id in the next request. null if no more pages. |

## ReelOwner { #reelowner }

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | *Always present.* |
| `profile_pic_url` | string | *Always present.* |
| `username` | string | *Always present.* |

## Resource { #resource }

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string | *Always present.* |
| `id` | string | *Always present.* |
| `video_url` | string or null |  |
| `thumbnail_url` | string | *Always present.* |
| `media_type` | integer | *Always present.* |
| `product_type` | string or null |  |
| `image_versions` | array of object |  |
| `video_versions` | array of object |  |
| `preview` | string or null |  |
| `carousel_parent_id` | string or null |  |
| `commerciality_status` | string or null |  |
| `taken_at` | integer or null |  |

## Share { #share }

Returned by [`/v1/share/by/code`](v1/search.md#get-v1sharebycode).

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string | *Always present.* |
| `type` | string | *Always present.* |

## ShopCollection { #shopcollection }

Подборка товаров магазина: вкладка витрины.

| Field | Type | Description |
|-------|------|-------------|
| `encoded_collection_id` | string | *Always present.* |
| `collection_type` | string | *Always present.* |
| `collection_page_id` | integer or null |  |
| `name` | string or null |  |

## ShopInfo { #shopinfo }

«About this shop»: com.bloks.www.bloks.commerce.about_shop

Returned by [`/v1/shop/about`](v1/shop.md#get-v1shopabout).

| Field | Type | Description |
|-------|------|-------------|
| `name` | string or null |  |
| `business_address` | string or null |  |
| `email` | string or null |  |
| `phone` | string or null |  |
| `website_url` | string or null |  |
| `privacy_policy_url` | string or null |  |
| `shop_logo_url` | string or null |  |

## ShopProduct { #shopproduct }

Returned by [`/v1/shop/products/by_collection/chunk`](v1/shop.md#get-v1shopproductsby_collectionchunk).

| Field | Type | Description |
|-------|------|-------------|
| `product_id` | string | *Always present.* |
| `merchant_id` | string | *Always present.* |
| `merchant_pk` | integer or null |  |
| `merchant_username` | string or null |  |
| `title` | string | *Always present.* |
| `price` | string or null |  |
| `full_price` | string or null |  |
| `price_amount` | number or null |  |
| `full_price_amount` | number or null |  |
| `image_url` | string or null |  |
| `image_id` | string or null |  |
| `image_width` | integer or null |  |
| `image_height` | integer or null |  |
| `external_url` | string or null |  |
| `checkout_style` | string or null |  |

## ShopStorefront { #shopstorefront }

Витрина магазина: com.bloks.www.minishops.storefront.ig

Returned by [`/v1/shop/storefront`](v1/shop.md#get-v1shopstorefront).

| Field | Type | Description |
|-------|------|-------------|
| `merchant_id` | string | *Always present.* |
| `merchant_pk` | integer | *Always present.* |
| `merchant_username` | string or null |  |
| `collections` | array of [`ShopCollection`](#shopcollection) | *Always present.* |
| `products` | array of [`ShopProduct`](#shopproduct) | *Always present.* |

## Story { #story }

Returned by [`/v1/user/stories`](v1/stories.md#get-v1userstories), [`/v1/user/stories/by/username`](v1/stories.md#get-v1userstoriesbyusername), [`/v1/story/by/url`](v1/stories.md#get-v1storybyurl), [`/v1/story/by/id`](v1/stories.md#get-v1storybyid).

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string | *Always present.* |
| `id` | string | *Always present.* |
| `code` | string | *Always present.* |
| `taken_at` | string (date-time) | *Always present.* |
| `media_type` | integer or null |  |
| `product_type` | string or null |  |
| `thumbnail_url` | string or null |  |
| `user` | [`UserShort`](#usershort) | *Always present.* |
| `video_url` | string or null |  |
| `video_duration` | number or null |  |
| `sponsor_tags` | array of [`UserShort`](#usershort) or null |  |
| `mentions` | array of [`StoryMention`](#storymention) | *Always present.* |
| `links` | array of [`StoryLink`](#storylink) | *Always present.* |
| `hashtags` | array of [`StoryHashtag`](#storyhashtag) | *Always present.* |
| `locations` | array of [`StoryLocation`](#storylocation) | *Always present.* |
| `stickers` | array of [`StorySticker`](#storysticker) | *Always present.* |
| `medias` | array of [`StoryMedia`](#storymedia) |  |

## StoryHashtag { #storyhashtag }

| Field | Type | Description |
|-------|------|-------------|
| `hashtag` | [`Hashtag`](#hashtag) | *Always present.* |
| `x` | number or null |  |
| `y` | number or null |  |
| `width` | number or null |  |
| `height` | number or null |  |

## StoryLink { #storylink }

| Field | Type | Description |
|-------|------|-------------|
| `webUri` | string | *Always present.* |
| `x` | number |  |
| `y` | number |  |
| `z` | number |  |
| `width` | number |  |
| `height` | number |  |
| `rotation` | number |  |

## StoryLocation { #storylocation }

| Field | Type | Description |
|-------|------|-------------|
| `location` | [`Location`](#location) | *Always present.* |
| `x` | number or null |  |
| `y` | number or null |  |
| `width` | number or null |  |
| `height` | number or null |  |

## StoryMedia { #storymedia }

| Field | Type | Description |
|-------|------|-------------|
| `x` | number |  |
| `y` | number |  |
| `z` | number |  |
| `width` | number |  |
| `height` | number |  |
| `rotation` | number |  |
| `is_pinned` | boolean or null |  |
| `is_hidden` | boolean or null |  |
| `is_sticker` | boolean or null |  |
| `is_fb_sticker` | boolean or null |  |
| `media_pk` | string | *Always present.* |
| `user_id` | string or null |  |
| `product_type` | string or null |  |
| `media_code` | string or null |  |

## StoryMention { #storymention }

| Field | Type | Description |
|-------|------|-------------|
| `user` | [`UserShort`](#usershort) | *Always present.* |
| `x` | number or null |  |
| `y` | number or null |  |
| `width` | number or null |  |
| `height` | number or null |  |

## StorySticker { #storysticker }

| Field | Type | Description |
|-------|------|-------------|
| `id` | string or null |  |
| `type` | string or null |  |
| `x` | number | *Always present.* |
| `y` | number | *Always present.* |
| `z` | integer or null |  |
| `width` | number | *Always present.* |
| `height` | number | *Always present.* |
| `rotation` | number or null |  |
| `story_link` | [`StoryStickerLink`](#storystickerlink) or null |  |
| `extra` | object or null |  |

## StoryStickerLink { #storystickerlink }

| Field | Type | Description |
|-------|------|-------------|
| `url` | string or null |  |
| `link_title` | string or null |  |
| `link_type` | string or null |  |
| `display_url` | string or null |  |

## Track { #track }

Returned by [`/v1/search/music`](v1/search.md#get-v1searchmusic).

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | *Always present.* |
| `title` | string | *Always present.* |
| `subtitle` | string | *Always present.* |
| `display_artist` | string | *Always present.* |
| `audio_cluster_id` | string | *Always present.* |
| `artist_id` | string or null |  |
| `cover_artwork_uri` | string | *Always present.* |
| `cover_artwork_thumbnail_uri` | string | *Always present.* |
| `progressive_download_url` | string or null |  |
| `fast_start_progressive_download_url` | string or null |  |
| `reactive_audio_download_url` | string or null |  |
| `highlight_start_times_in_ms` | array of integer | *Always present.* |
| `is_explicit` | boolean | *Always present.* |
| `dash_manifest` | string | *Always present.* |
| `has_lyrics` | boolean | *Always present.* |
| `audio_asset_id` | string | *Always present.* |
| `duration_in_ms` | integer | *Always present.* |
| `dark_message` | string or null |  |
| `allows_saving` | boolean | *Always present.* |
| `territory_validity_periods` | object or null |  |

## User { #user }

Returned by [`/v1/user/by/username`](v1/user.md#get-v1userbyusername), [`/v1/user/by/id`](v1/user.md#get-v1userbyid), [`/v1/user/by/url`](v1/user.md#get-v1userbyurl).

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string or integer | *Always present.* |
| `username` | string or null |  |
| `full_name` | string or null |  |
| `is_private` | boolean or null |  |
| `profile_pic_url` | string or null |  |
| `profile_pic_url_hd` | string or null |  |
| `is_verified` | boolean or null |  |
| `media_count` | integer or null |  |
| `follower_count` | integer or null |  |
| `following_count` | integer or null |  |
| `biography` | string or null |  |
| `external_url` | string or null |  |
| `account_type` | integer or null |  |
| `is_business` | boolean or null |  |
| `public_email` | string or null |  |
| `contact_phone_number` | string or null |  |
| `public_phone_country_code` | string or null |  |
| `public_phone_number` | string or null |  |
| `business_contact_method` | string or null |  |
| `business_category_name` | string or null |  |
| `category_name` | string or null |  |
| `category` | string or null |  |
| `address_street` | string or null |  |
| `city_id` | string or integer or null |  |
| `city_name` | string or null |  |
| `latitude` | number or null |  |
| `longitude` | number or null |  |
| `zip` | string or null |  |
| `instagram_location_id` | string or null |  |
| `interop_messaging_user_fbid` | string or integer or null |  |

## UserReel { #userreel }

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | *Always present.* |
| `expiring_at` | integer | *Always present.* |
| `has_pride_media` | boolean | *Always present.* |
| `latest_reel_media` | integer or null |  |
| `seen` | integer or null |  |
| `owner` | [`ReelOwner`](#reelowner) | *Always present.* |

## UserShort { #usershort }

Returned by [`/gql/user/following/chunk`](gql/index.md#get-gqluserfollowingchunk), [`/v1/user/search/following`](v1/user.md#get-v1usersearchfollowing), [`/v1/user/search/followers`](v1/user.md#get-v1usersearchfollowers), [`/v1/user/following/chunk`](v1/user.md#get-v1userfollowingchunk), [`/v1/user/followers/chunk`](v1/user.md#get-v1userfollowerschunk), [`/gql/user/stories/typed`](gql/index.md#get-gqluserstoriestyped), [`/v1/media/likers`](v1/media.md#get-v1medialikers), [`/v1/media/user`](v1/media.md#get-v1mediauser), [`/v1/search/users`](v1/search.md#get-v1searchusers).

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string or integer | *Always present.* |
| `id` | string or integer or null |  |
| `username` | string or null |  |
| `full_name` | string or null |  |
| `profile_pic_url` | string or null |  |
| `profile_pic_url_hd` | string or null |  |
| `is_private` | boolean or null |  |
| `stories` | array |  |
| `is_verified` | boolean or null |  |
| `account_badges` | array or null |  |

## UserShortWithReel { #usershortwithreel }

Returned by [`/gql/user/followers/chunk`](gql/index.md#get-gqluserfollowerschunk).

| Field | Type | Description |
|-------|------|-------------|
| `pk` | string or integer | *Always present.* |
| `id` | string or integer or null |  |
| `username` | string or null |  |
| `full_name` | string or null |  |
| `profile_pic_url` | string or null |  |
| `profile_pic_url_hd` | string or null |  |
| `is_private` | boolean or null |  |
| `stories` | array |  |
| `is_verified` | boolean or null |  |
| `account_badges` | array or null |  |
| `reel` | [`UserReel`](#userreel) | *Always present.* |

## Usertag { #usertag }

| Field | Type | Description |
|-------|------|-------------|
| `user` | [`UserShort`](#usershort) | *Always present.* |
| `x` | number | *Always present.* |
| `y` | number | *Always present.* |
