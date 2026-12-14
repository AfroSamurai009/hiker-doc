# GraphQL API

Instagram GraphQL endpoints with cursor-based pagination.

!!! info "Authentication & errors"
    All endpoints require `x-access-key` header. See [Authentication](../../getting-started/authentication.md). Error responses: [Response Codes](../response-codes.md).

**Endpoints:** [`/g2/hashtag/medias`](#get-g2hashtagmedias) | [`/g2/location/by/id`](#get-g2locationbyid) | [`/g2/location/web/by/id`](#get-g2locationwebbyid) | [`/g2/media/comments`](#get-g2mediacomments) | [`/g2/user/clips`](#get-g2userclips) | [`/g2/user/followers`](#get-g2userfollowers) | [`/g2/user/followers/search`](#get-g2userfollowerssearch) | [`/g2/user/following`](#get-g2userfollowing) | [`/g2/user/following/search`](#get-g2userfollowingsearch) | [`/g2/user/medias`](#get-g2usermedias) | [`/g2/user/posts`](#get-g2userposts) | [`/g2/user/reposts`](#get-g2userreposts) | [`/g2/user/tagged`](#get-g2usertagged) | [`/gql/comment/likers/chunk`](#get-gqlcommentlikerschunk) | [`/gql/highlight/by/id`](#get-gqlhighlightbyid) | [`/gql/media/clips_metadata`](#get-gqlmediaclips_metadata) | [`/gql/media/likers`](#get-gqlmedialikers) | [`/gql/media/usertags`](#get-gqlmediausertags) | [`/gql/topsearch`](#get-gqltopsearch) | [`/gql/user/about`](#get-gqluserabout) | [`/gql/user/clips`](#get-gqluserclips) | [`/gql/user/followers/chunk`](#get-gqluserfollowerschunk) | [`/gql/user/following/chunk`](#get-gqluserfollowingchunk) | [`/gql/user/highlights`](#get-gqluserhighlights) | [`/gql/user/medias`](#get-gqlusermedias) | [`/gql/user/reposts`](#get-gqluserreposts) | [`/gql/user/stories`](#get-gqluserstories) | [`/gql/user/stories/typed`](#get-gqluserstoriestyped) | [`/gql/user/web_profile_info`](#get-gqluserweb_profile_info)

---

### GET /g2/hashtag/medias

Hashtag media the way the Instagram app shows them: reels and posts
ranked by relevance, not sorted by date, no top/recent tabs. There is no
route for the newest posts: Instagram no longer serves hashtag media by
date. First page usually has ~8 items (sometimes 20), next pages ~20.
page_id expires in 24 hours.

By default, suspicious first pages (empty or a header/filler unit) trigger
a hashtag existence check. A fresh positive cache entry (5 minutes) skips
that lookup at no extra cost. Otherwise the lookup is billed normally:
a successful page can cost reqs=2 instead of 1. Failed-attempt and error
billing rules are unchanged; reqs=2 is not charged on every request.

force=true skips the existence check and its cost. A missing hashtag may
then return unrelated media or an empty 200 instead of 404. Empty-page
and upstream-error retries still apply. A cached positive result may be
stale for up to 5 minutes after a hashtag becomes unavailable. Returns a list of Media objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `name` | string | Yes | Name |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip hashtag existence check; may return unrelated media or empty 200 for a missing hashtag |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/hashtag/medias?name=love"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/hashtag/medias",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"name": "love"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/hashtag/medias?name=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "items": [
      {
        "__typename": "XDTMediaDict",
        "strong_id__": "4000991902298128551_5488851271",
        "__is_XDTMediaDict": true,
        "id": "4000991902298128551_5488851271",
        "audience": null,
        "attribution": null,
        "autodub_status": null,
        "audio": null,
        "basel_encoding_timeout": null,
        "carousel_last_edited_at": null,
        "lightweight_carousel": null,
        "carousel_media_count": null,
        "carousel_media_pending_post_count": null,
        "code": "DeGYO_dscCn",
        "content_views_count": null,
        "device_timestamp": 1791175422180980,
        "dynamic_ad_carousel_card_starting_index": null,
        "fbid": "17907006462563921",
        "has_views_fetching": true,
        "has_views_fetching_on_search_grid": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra3-1.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra3-1.cdninstagram.com/...",
              "width": 640
            }
          },
          "animated_thumbnail_spritesheet_info_candidates": null,
          "candidates": [
            {
              "height": 1333,
              "scans_profile": "e35",
              "url": "https://scontent-fra3-2.cdninstagram.com/...",
              "width": 750
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 526,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_urls": [
                "https://scontent-fra5-1.cdninstagram.com/v/t51.71878-15/837888061_1108735758410708_3508385496173788919_n.jpg?_nc_cat=108&_nc_map=urlgen_bucketless&ccb=7-5&_nc_sid=efdbef&_nc_ohc=fkZdRga3k6EQ7kNvwGg1dkC&_nc_oc=Adpfdv12QXzDeeOjOlsjumYCbfitW8OKDB-aLhjpunbyV1N5QiEImRG9QlrK4Ie_7AE&_nc_ad=z-m&_nc_cid=0&_nc_zt=23&_nc_ht=scontent-fra5-1.cdninstagram.com&_nc_gid=lkfnF4RdfUy82X88GLCAnw&_nc_ss=723ba&oh=00_AQSIM3P4BPqa8zKpuOyoIsoTVSgC9rXYBett0ZwpElUZ6A&oe=6AFCD992"
              ],
              "sprite_width": 1500,
              "thumbnail_duration": 0.13491428571429,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "video_length": 14.166
            }
          }
        },
        "injected": null,
        "product_type": "clips",
        "is_dash_eligible": 1,
        "is_paid_partnership": false,
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "5488851271",
          "account_badges": [],
          "account_type": 3,
          "ai_agent_owner_username": null,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "eligible_for_text_app_activation_badge": false,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": true,
            "connected_member_count": 0,
            "fan_club_id": "27186428557723420",
            "fan_club_name": "",
            "fan_consideration_page_revamp_eligiblity": {
              "should_show_content_preview": false,
              "should_show_social_context": false
            },
            "has_created_ssc": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_gifting_eligible": false,
            "is_fan_club_referral_eligible": false,
            "largest_public_bc_id": null,
            "subscriber_count": 29
          },
          "fbid_v2": "17841405378156106",
          "feed_post_reshare_disabled": false,
          "full_name": "Erica 🌸",
          "has_anonymous_profile_picture": false,
          "interop_messaging_user_fbid": "100612158009427",
          "is_ai_user": null,
          "is_favorite": false,
          "is_ring_creator": false,
          "is_unpublished": false,
          "latest_reel_media": null,
          "liked_clips_count": null,
          "live_broadcast_id": null,
          "profile_pic_id": "3721645377620752699_5488851271",
          "profile_pic_url": "https://scontent-fra3-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "reel_media_seen_timestamp": null,
          "search_social_context": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "show_ring_award": false,
          "text_post_app_take_a_break_setting": null,
          "third_party_downloads_enabled": 1,
          "transparency_label": null,
          "transparency_product": null,
          "transparency_product_enabled": false,
          "user_activation_info": {
            "activation_type": null
          },
          "username": "thehillsfamilyy",
          "views_on_grid_status": "SHOW_VIEWS_ON_GRID",
          "id": "5488851271",
          "has_onboarded_to_text_post_app": null,
          "is_active": null,
          "is_private": false,
          "is_verified": false,
          "__is_XDTUserDict": true,
          "follower_count": 59583,
          "social_context": null
        },
        "media_overlay_info": null,
        "is_reel_media": null,
        "is_seen": null,
        "media_type": 2,
        "carousel_media": null,
        "like_and_view_counts_disabled": false,
        "logging_info_token": null,
        "more_carousel_media_available": null,
        "number_of_qualities": 3,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQU81M1BKQ3h5M09jcWFidWNPX2FSVjY0MDAwOTkxOTAyMjk4MTI4NTUxIiwic2VydmVyX3Rva2VuIjoiMTc5NDU3NzYyMDc5MHw0MDAwOTkxOTAyMjk4MTI4NTUxfDY1NDIyMjYxOTk2fDRjNDFmMGEzNTk2ZmI0MWQ1NzlmYWFhOTczNWJhNDcwNWEzZTc3MjRlNWM4MGNkMDlhYzhhNDE0NzEyZmQ0YmMifSwic2lnbmF0dXJlIjoiIn0=",
        "original_height": 1280,
        "original_width": 720,
        "permalink": "https://www.instagram.com/reel/DeGYO_dscCn/",
        "pk": "4000991902298128551",
        "play_count": 4180317,
        "taken_at": 1791175448,
        "tallest_media_aspect_ratio": null,
        "total_carousel_media_count": null,
        "translated_video_subtitles": null,
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "video_duration": 14.166,
        "video_imf_spec": null,
        "video_sticker_locales": [],
        "video_subtitles_confidence": null,
        "video_subtitles_enabled": true,
        "video_subtitles_generated": null,
        "video_subtitles_locale": "en_US",
        "video_subtitles_translations_enabled": null,
        "video_subtitles_uri": "https://scontent-fra3-1.cdninstagram.com/...",
        "video_versions": [
          {
            "height": 1280,
            "id": "1421717663385078v",
            "type": 101,
            "url": "https://scontent-fra3-2.cdninstagram.com/...",
            "width": 720
          }
        ],
        "view_count": null,
        "visibility": null,
        "ai_interactive_embodiment_attachment_style_info": null,
        "are_remixes_crosspostable": true,
        "branded_content_ads_boost_post_tokens": null,
        "can_modify_carousel": null,
        "can_see_insights_as_brand": false,
        "can_view_more_preview_comments": false,
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "17907006558563921",
          "pk": "17907006558563921",
          "bit_flags": 0,
          "content_type": "comment",
          "created_at": 1791175427,
          "created_at_utc": 1791175427,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "4000991902298128551",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "💕 #foryou #love #explore #relationshipgoals❤️ #viral",
          "text_translation": null,
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "5488851271",
            "__is_XDTUserDict": true,
            "id": "5488851271",
            "has_onboarded_to_text_post_app": null,
            "is_active": null,
            "is_private": false,
            "is_verified": false,
            "fbid_v2": "17841405378156106",
            "follower_count": 59583,
            "full_name": "Erica 🌸",
            "profile_pic_id": "3721645377620752699_5488851271",
            "profile_pic_url": "https://scontent-fra3-2.cdninstagram.com/...",
            "social_context": null,
            "username": "thehillsfamilyy"
          }
        },
        "caption_is_edited": false,
        "client_cache_key": "NDAwMDk5MTkwMjI5ODEyODU1MQ==.3",
        "clips_attribution_info": null,
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [],
        "comment_count": 918,
        "commenting_disabled_for_viewer": null,
        "comments_disabled": null,
        "dominant_color": null,
        "facepile_top_likers": null,
        "fb_like_count": 7469,
        "fb_play_count": 548154,
        "filter_type": 0,
        "fundraiser_tag": {
          "beneficiary_name": null,
          "beneficiary_username": null,
          "can_viewer_donate": null,
          "can_viewer_remove_fundraiser_tag": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_owner_username": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "is_media_owner_fundraiser_owner": null,
          "progress_str": null,
          "show_fundraiser_owner_attribution": null,
          "thumbnail_display_url": null
        },
        "gizmo_content_url": null,
        "has_audio": true,
        "has_liked": false,
        "hide_view_all_comment_entrypoint": true,
        "media_notes": {
          "items": []
        },
        "media_repost_count": 6665,
        "horizon_attribution_info": null,
        "igtv_series_info": null,
        "igtv_shopping_info": null,
        "collection_media": null,
        "invited_coauthor_producers": [],
        "is_artist_pick": null,
        "is_fb_only": null,
        "is_in_profile_grid": false,
        "is_internal_only": null,
        "is_post_live": null,
        "is_interactive_content": null,
        "is_post_live_clips_media": false,
        "is_social_ufi_disabled": false,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "like_count": 82785,
        "share_count_disabled": false,
        "snippets_attribution_info": null,
        "music_metadata": null,
        "organic_cta_type": null,
        "original_media_has_visual_reply_media": false,
        "photo_of_you": null,
        "product_tags": null,
        "profile_grid_control_enabled": false,
        "reshare_count": 70308,
        "floating_context_items": [],
        "shop_routing_user_id": null,
        "should_request_ads": false,
        "social_context": [],
        "sponsor_tags": null,
        "story_notify_me_stickers": null,
        "story_polls": null,
        "story_prompts": null,
        "story_sliders": null,
        "subscription_media_visibility": null,
        "byoa_langs": null,
        "snippets_overlays": null,
        "title": null,
        "usertags": null,
        "video_subtitles_status": null,
        "visual_comment_reply_sticker_info": null,
        "top_likers": [],
        "related_ads_pivots_media_info": "HANDLED_BY_ASYNC_RAP_ELIGIBILITY",
        "is_eligible_for_shoppable_everything": null,
        "visual_replies_info": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_by_sponsor": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "can_reply": null,
        "can_viewer_reshare": true,
        "can_viewer_save": true,
        "clips_tab_pinned_user_ids": [],
        "clips_trial": null,
        "comment_inform_treatment": {
          "should_have_inform_treatment": false,
          "text": ""
        },
        "comment_likes_enabled": true,
        "creative_config": null,
        "crosspost_metadata": {
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "cta_rendering_config": {
          "multiple_cta_style": null,
          "primary_cta_type": "NONE",
          "primary_cta": {
            "cta_type": null,
            "enable_swap_for_cdd": true,
            "enable_swap_for_rap": false
          },
          "secondary_cta_type": null,
          "secondary_cta": null
        },
        "deleted_reason": 0,
        "enable_media_notes_production": true,
        "enable_waist": true,
        "explore_hide_comments": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "ai_label_info": null,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "has_more_comments": true,
        "has_reshares": null,
        "has_shared_to_fb": 0,
        "has_viewer_saved": null,
        "ig_media_sharing_disabled": false,
        "inventory_source": null,
        "media_reposter_bottomsheet_enabled": false,
        "media_ui_attributions_data": [],
        "mezql_token": "",
        "open_carousel_show_follow_button": null,
        "open_carousel_submission_state": null,
        "wearable_attribution_info": null,
        "is_comments_gif_composer_enabled": true,
        "is_photo_comments_composer_enabled_for_author": true,
        "is_currently_promoting_by_sponsor": null,
        "is_organic_product_tagging_eligible": true,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_shared_from_basel": null,
        "is_third_party_downloads_eligible": true,
        "lat": null,
        "lng": null,
        "location": null,
        "mashup_info": null,
        "max_num_visible_preview_comments": 2,
        "media_appreciation_settings": null,
        "media_attributions_data": [],
        "media_cropping_info": null,
        "media_notice": null,
        "preview": null,
        "sharing_friction_info": {
          "should_have_sharing_friction": false
        },
        "subscribe_cta_visible": false,
        "thumbnails": null,
        "clips_captions": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "sticker_translations_enabled": null,
        "upcoming_event": null,
        "view_state_item_type": 128,
        "is_eligible_for_visual_discovery": null,
        "visual_discovery_ineligibility_reason": null,
        "voice_translations_consumption_data": null,
        "xpost_deny_reason": null
      },
      {
        "__typename": "XDTMediaDict",
        "strong_id__": "4026134509283417205_31542085559",
        "__is_XDTMediaDict": true,
        "id": "4026134509283417205_31542085559",
        "audience": null,
        "attribution": null,
        "autodub_status": null,
        "audio": null,
        "basel_encoding_timeout": null,
        "carousel_last_edited_at": null,
        "lightweight_carousel": null,
        "carousel_media_count": null,
        "carousel_media_pending_post_count": null,
        "code": "DfftAE7x5x1",
        "content_views_count": null,
        "device_timestamp": 1794172650454704,
        "dynamic_ad_carousel_card_starting_index": null,
        "fbid": "18043140596837029",
        "has_views_fetching": true,
        "has_views_fetching_on_search_grid": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra3-1.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra3-1.cdninstagram.com/...",
              "width": 640
            }
          },
          "animated_thumbnail_spritesheet_info_candidates": null,
          "candidates": [
            {
              "height": 1280,
              "scans_profile": "e15",
              "url": "https://scontent-fra5-1.cdninstagram.com/...",
              "width": 720
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 665,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_urls": [
                "https://scontent-fra5-1.cdninstagram.com/v/t51.71878-15/900502181_2403756973696050_8915696649668798703_n.jpg?_nc_cat=109&_nc_map=urlgen_bucketless&ccb=7-5&_nc_sid=efdbef&_nc_ohc=mx6yQEiysEkQ7kNvwEdzJcz&_nc_oc=Adqe74iLQmOhrRbvkHbMfhwL8QSgNHnCA25Vh25lN1_n2xoYdUkQqau2K4OwMqd31vA&_nc_ad=z-m&_nc_cid=0&_nc_zt=23&_nc_ht=scontent-fra5-1.cdninstagram.com&_nc_gid=lkfnF4RdfUy82X88GLCAnw&_nc_ss=723ba&oh=00_AQTABfsFDUjxHuMtkqw1ddmF5SP17S8S0YCUNAUnZOf8Cw&oe=6AFCF9A3"
              ],
              "sprite_width": 1500,
              "thumbnail_duration": 0.14305714285714,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "video_length": 15.021
            }
          }
        },
        "injected": null,
        "product_type": "clips",
        "is_dash_eligible": 1,
        "is_paid_partnership": false,
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "31542085559",
          "account_badges": [],
          "account_type": 3,
          "ai_agent_owner_username": null,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "eligible_for_text_app_activation_badge": false,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": true,
            "connected_member_count": 0,
            "fan_club_id": "29259226240381565",
            "fan_club_name": "",
            "fan_consideration_page_revamp_eligiblity": {
              "should_show_content_preview": false,
              "should_show_social_context": false
            },
            "has_created_ssc": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_gifting_eligible": false,
            "is_fan_club_referral_eligible": false,
            "largest_public_bc_id": null,
            "subscriber_count": 3
          },
          "fbid_v2": "17841431606782760",
          "feed_post_reshare_disabled": false,
          "full_name": "Miso & Luna",
          "has_anonymous_profile_picture": false,
          "interop_messaging_user_fbid": "18100658561053560",
          "is_ai_user": null,
          "is_favorite": false,
          "is_ring_creator": false,
          "is_unpublished": false,
          "latest_reel_media": null,
          "liked_clips_count": null,
          "live_broadcast_id": null,
          "profile_pic_id": "4016473575669800455_31542085559",
          "profile_pic_url": "https://scontent-fra5-1.cdninstagram.com/...",
          "reel_auto_archive": null,
          "reel_media_seen_timestamp": null,
          "search_social_context": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "show_ring_award": false,
          "text_post_app_take_a_break_setting": null,
          "third_party_downloads_enabled": 2,
          "transparency_label": null,
          "transparency_product": null,
          "transparency_product_enabled": false,
          "user_activation_info": {
            "activation_type": null
          },
          "username": "misoandluna_official",
          "views_on_grid_status": "SHOW_VIEWS_ON_GRID",
          "id": "31542085559",
          "has_onboarded_to_text_post_app": null,
          "is_active": null,
          "is_private": false,
          "is_verified": false,
          "__is_XDTUserDict": true,
          "follower_count": 60137,
          "social_context": null
        },
        "media_overlay_info": null,
        "is_reel_media": null,
        "is_seen": null,
        "media_type": 2,
        "carousel_media": null,
        "like_and_view_counts_disabled": false,
        "logging_info_token": null,
        "more_carousel_media_available": null,
        "number_of_qualities": 5,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQU81M1BKQ3h5M09jcWFidWNPX2FSVjY0MDI2MTM0NTA5MjgzNDE3MjA1Iiwic2VydmVyX3Rva2VuIjoiMTc5NDU3NzYyMDc5Nnw0MDI2MTM0NTA5MjgzNDE3MjA1fDY1NDIyMjYxOTk2fDFjN2E3YjFlNzMyNWI1Yzk5MTkyYzIzODlhYWNkYjgxMGI4NDFmOGViZmZhMWJkYWYzMTNlMmZkMDQ1MWJhYmMifSwic2lnbmF0dXJlIjoiIn0=",
        "original_height": 1920,
        "original_width": 1080,
        "permalink": "https://www.instagram.com/reel/DfftAE7x5x1/",
        "pk": "4026134509283417205",
        "play_count": 22282571,
        "taken_at": 1794172700,
        "tallest_media_aspect_ratio": null,
        "total_carousel_media_count": null,
        "translated_video_subtitles": null,
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "video_duration": 15.021,
        "video_imf_spec": null,
        "video_sticker_locales": [
          "en",
          "es",
          "pt"
        ],
        "video_subtitles_confidence": null,
        "video_subtitles_enabled": true,
        "video_subtitles_generated": null,
        "video_subtitles_locale": "en_US",
        "video_subtitles_translations_enabled": null,
        "video_subtitles_uri": "https://scontent-fra3-1.cdninstagram.com/...",
        "video_versions": [
          {
            "height": 1280,
            "id": "1826421218482849v",
            "type": 101,
            "url": "https://scontent-fra3-1.cdninstagram.com/...",
            "width": 720
          }
        ],
        "view_count": null,
        "visibility": null,
        "ai_interactive_embodiment_attachment_style_info": null,
        "are_remixes_crosspostable": true,
        "branded_content_ads_boost_post_tokens": null,
        "can_modify_carousel": null,
        "can_see_insights_as_brand": false,
        "can_view_more_preview_comments": false,
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "18043140617837029",
          "pk": "18043140617837029",
          "bit_flags": 0,
          "content_type": "comment",
          "created_at": 1794172690,
          "created_at_utc": 1794172690,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "4026134509283417205",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "A healthy relationship means always finding your way back to each other ❤️🐻 Choosing love over being right, every single time. 🥺🐻☺️",
          "text_translation": null,
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "31542085559",
            "__is_XDTUserDict": true,
            "id": "31542085559",
            "has_onboarded_to_text_post_app": null,
            "is_active": null,
            "is_private": false,
            "is_verified": false,
            "fbid_v2": "17841431606782760",
            "follower_count": 60137,
            "full_name": "Miso & Luna",
            "profile_pic_id": "4016473575669800455_31542085559",
            "profile_pic_url": "https://scontent-fra5-1.cdninstagram.com/...",
            "social_context": null,
            "username": "misoandluna_official"
          }
        },
        "caption_is_edited": false,
        "client_cache_key": "NDAyNjEzNDUwOTI4MzQxNzIwNQ==.3",
        "clips_attribution_info": null,
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [],
        "comment_count": 1351,
        "commenting_disabled_for_viewer": null,
        "comments_disabled": null,
        "dominant_color": null,
        "facepile_top_likers": null,
        "fb_like_count": null,
        "fb_play_count": null,
        "filter_type": 0,
        "fundraiser_tag": {
          "beneficiary_name": null,
          "beneficiary_username": null,
          "can_viewer_donate": null,
          "can_viewer_remove_fundraiser_tag": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_owner_username": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "is_media_owner_fundraiser_owner": null,
          "progress_str": null,
          "show_fundraiser_owner_attribution": null,
          "thumbnail_display_url": null
        },
        "gizmo_content_url": null,
        "has_audio": true,
        "has_liked": false,
        "hide_view_all_comment_entrypoint": true,
        "media_notes": {
          "items": []
        },
        "media_repost_count": 22769,
        "horizon_attribution_info": null,
        "igtv_series_info": null,
        "igtv_shopping_info": null,
        "collection_media": null,
        "invited_coauthor_producers": [],
        "is_artist_pick": null,
        "is_fb_only": null,
        "is_in_profile_grid": false,
        "is_internal_only": null,
        "is_post_live": null,
        "is_interactive_content": null,
        "is_post_live_clips_media": false,
        "is_social_ufi_disabled": false,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "like_count": 486311,
        "share_count_disabled": false,
        "snippets_attribution_info": null,
        "music_metadata": null,
        "organic_cta_type": null,
        "original_media_has_visual_reply_media": false,
        "photo_of_you": null,
        "product_tags": null,
        "profile_grid_control_enabled": false,
        "reshare_count": 774921,
        "floating_context_items": [],
        "shop_routing_user_id": null,
        "should_request_ads": false,
        "social_context": [],
        "sponsor_tags": null,
        "story_notify_me_stickers": null,
        "story_polls": null,
        "story_prompts": null,
        "story_sliders": null,
        "subscription_media_visibility": null,
        "byoa_langs": null,
        "snippets_overlays": null,
        "title": null,
        "usertags": null,
        "video_subtitles_status": null,
        "visual_comment_reply_sticker_info": null,
        "top_likers": [],
        "related_ads_pivots_media_info": "HANDLED_BY_ASYNC_RAP_ELIGIBILITY",
        "is_eligible_for_shoppable_everything": null,
        "visual_replies_info": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_by_sponsor": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "can_reply": null,
        "can_viewer_reshare": true,
        "can_viewer_save": true,
        "clips_tab_pinned_user_ids": [
          "31542085559"
        ],
        "clips_trial": null,
        "comment_inform_treatment": {
          "should_have_inform_treatment": false,
          "text": ""
        },
        "comment_likes_enabled": true,
        "creative_config": null,
        "crosspost_metadata": {
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "cta_rendering_config": {
          "multiple_cta_style": null,
          "primary_cta_type": "NONE",
          "primary_cta": {
            "cta_type": null,
            "enable_swap_for_cdd": true,
            "enable_swap_for_rap": false
          },
          "secondary_cta_type": null,
          "secondary_cta": null
        },
        "deleted_reason": 0,
        "enable_media_notes_production": true,
        "enable_waist": true,
        "explore_hide_comments": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "ai_label_info": {
          "attribution_label_text": null,
          "content_sheet_sections": [],
          "gen_ai_detection_method": "CLASSIFIER_SCORE_HIGH",
          "should_read_attribution_label": true,
          "subtitle_text": "Likely made with AI"
        },
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "has_more_comments": true,
        "has_reshares": null,
        "has_shared_to_fb": 0,
        "has_viewer_saved": null,
        "ig_media_sharing_disabled": false,
        "inventory_source": null,
        "media_reposter_bottomsheet_enabled": false,
        "media_ui_attributions_data": [],
        "mezql_token": "",
        "open_carousel_show_follow_button": null,
        "open_carousel_submission_state": null,
        "wearable_attribution_info": null,
        "is_comments_gif_composer_enabled": true,
        "is_photo_comments_composer_enabled_for_author": true,
        "is_currently_promoting_by_sponsor": null,
        "is_organic_product_tagging_eligible": true,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_shared_from_basel": null,
        "is_third_party_downloads_eligible": false,
        "lat": null,
        "lng": null,
        "location": null,
        "mashup_info": null,
        "max_num_visible_preview_comments": 2,
        "media_appreciation_settings": null,
        "media_attributions_data": [],
        "media_cropping_info": null,
        "media_notice": null,
        "preview": null,
        "sharing_friction_info": {
          "should_have_sharing_friction": false
        },
        "subscribe_cta_visible": false,
        "thumbnails": null,
        "clips_captions": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "sticker_translations_enabled": null,
        "upcoming_event": null,
        "view_state_item_type": 128,
        "is_eligible_for_visual_discovery": null,
        "visual_discovery_ineligibility_reason": null,
        "voice_translations_consumption_data": null,
        "xpost_deny_reason": null
      },
      {
        "__typename": "XDTMediaDict",
        "strong_id__": "4017590236172549227_19549107330",
        "__is_XDTMediaDict": true,
        "id": "4017590236172549227_19549107330",
        "audience": null,
        "attribution": null,
        "autodub_status": null,
        "audio": null,
        "basel_encoding_timeout": null,
        "carousel_last_edited_at": null,
        "lightweight_carousel": null,
        "carousel_media_count": null,
        "carousel_media_pending_post_count": null,
        "code": "DfBWQigJHxr",
        "content_views_count": null,
        "device_timestamp": 1793154092199535,
        "dynamic_ad_carousel_card_starting_index": null,
        "fbid": "18133310038668699",
        "has_views_fetching": true,
        "has_views_fetching_on_search_grid": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra5-1.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra5-1.cdninstagram.com/...",
              "width": 640
            }
          },
          "animated_thumbnail_spritesheet_info_candidates": null,
          "candidates": [
            {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra5-1.cdninstagram.com/...",
              "width": 640
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 833,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_urls": [
                "https://scontent-fra3-2.cdninstagram.com/v/t51.71878-15/870182322_1651697356428569_9204374468767011400_n.jpg?_nc_cat=102&_nc_map=urlgen_bucketless&ccb=7-5&_nc_sid=efdbef&_nc_ohc=ny7jVmEOXcsQ7kNvwFTteFf&_nc_oc=Adohad_PUZGN_rqlsXWe1qhH4v23jRWTnVkkDUa1XF2H7xXPrzlGrTHMUwjeTAPSRfs&_nc_ad=z-m&_nc_cid=0&_nc_zt=23&_nc_ht=scontent-fra3-2.cdninstagram.com&_nc_gid=lkfnF4RdfUy82X88GLCAnw&_nc_ss=723ba&oh=00_AQRIwnlE6M1A2UXISuDVkGf7aHvOEcjBjfQxvt74IKJ-yg&oe=6AFCE568"
              ],
              "sprite_width": 1500,
              "thumbnail_duration": 0.066342857142857,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "video_length": 6.966
            }
          }
        },
        "injected": null,
        "product_type": "clips",
        "is_dash_eligible": 1,
        "is_paid_partnership": false,
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "19549107330",
          "account_badges": [],
          "account_type": 3,
          "ai_agent_owner_username": null,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "eligible_for_text_app_activation_badge": false,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_created_ssc": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_gifting_eligible": null,
            "is_fan_club_referral_eligible": null,
            "largest_public_bc_id": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841419539913638",
          "feed_post_reshare_disabled": false,
          "full_name": "Joey Starr",
          "has_anonymous_profile_picture": false,
          "interop_messaging_user_fbid": "119192686136865",
          "is_ai_user": null,
          "is_favorite": false,
          "is_ring_creator": false,
          "is_unpublished": false,
          "latest_reel_media": null,
          "liked_clips_count": null,
          "live_broadcast_id": null,
          "profile_pic_id": "3070369045984037565_19549107330",
          "profile_pic_url": "https://scontent-fra5-1.cdninstagram.com/...",
          "reel_auto_archive": null,
          "reel_media_seen_timestamp": null,
          "search_social_context": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "show_ring_award": false,
          "text_post_app_take_a_break_setting": null,
          "third_party_downloads_enabled": 1,
          "transparency_label": null,
          "transparency_product": null,
          "transparency_product_enabled": false,
          "user_activation_info": {
            "activation_type": null
          },
          "username": "another_adventure_gram",
          "views_on_grid_status": "SHOW_VIEWS_ON_GRID",
          "id": "19549107330",
          "has_onboarded_to_text_post_app": null,
          "is_active": null,
          "is_private": false,
          "is_verified": true,
          "__is_XDTUserDict": true,
          "follower_count": 941003,
          "social_context": null
        },
        "media_overlay_info": null,
        "is_reel_media": null,
        "is_seen": null,
        "media_type": 2,
        "carousel_media": null,
        "like_and_view_counts_disabled": false,
        "logging_info_token": null,
        "more_carousel_media_available": null,
        "number_of_qualities": 3,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQU81M1BKQ3h5M09jcWFidWNPX2FSVjY0MDE3NTkwMjM2MTcyNTQ5MjI3Iiwic2VydmVyX3Rva2VuIjoiMTc5NDU3NzYyMDk4NXw0MDE3NTkwMjM2MTcyNTQ5MjI3fDY1NDIyMjYxOTk2fDYyYThjOTA5OTdhZjk1ZWZjY2Q4YjUyZWI0ZDI5YjYxZGQ1NzAwMzE1MmE3MWYwOWQyM2ZjZTM2MmUyZDMzN2IifSwic2lnbmF0dXJlIjoiIn0=",
        "original_height": 1280,
        "original_width": 720,
        "permalink": "https://www.instagram.com/reel/DfBWQigJHxr/",
        "pk": "4017590236172549227",
        "play_count": 70556538,
        "taken_at": 1793293410,
        "tallest_media_aspect_ratio": null,
        "total_carousel_media_count": null,
        "translated_video_subtitles": null,
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "video_duration": 6.966,
        "video_imf_spec": null,
        "video_sticker_locales": [
          "en",
          "es",
          "pt"
        ],
        "video_subtitles_confidence": null,
        "video_subtitles_enabled": true,
        "video_subtitles_generated": null,
        "video_subtitles_locale": null,
        "video_subtitles_translations_enabled": null,
        "video_subtitles_uri": null,
        "video_versions": [
          {
            "height": 1280,
            "id": "1773643268094664v",
            "type": 101,
            "url": "https://scontent-fra3-2.cdninstagram.com/...",
            "width": 720
          }
        ],
        "view_count": null,
        "visibility": null,
        "ai_interactive_embodiment_attachment_style_info": null,
        "are_remixes_crosspostable": true,
        "branded_content_ads_boost_post_tokens": null,
        "can_modify_carousel": null,
        "can_see_insights_as_brand": false,
        "can_view_more_preview_comments": false,
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "18133310053668699",
          "pk": "18133310053668699",
          "bit_flags": 0,
          "content_type": "comment",
          "created_at": 1793154103,
          "created_at_utc": 1793154103,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "4017590236172549227",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "You are something special. Don’t forget that. #travel #positivity #love",
          "text_translation": null,
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "19549107330",
            "__is_XDTUserDict": true,
            "id": "19549107330",
            "has_onboarded_to_text_post_app": null,
            "is_active": null,
            "is_private": false,
            "is_verified": true,
            "fbid_v2": "17841419539913638",
            "follower_count": 941003,
            "full_name": "Joey Starr",
            "profile_pic_id": "3070369045984037565_19549107330",
            "profile_pic_url": "https://scontent-fra5-1.cdninstagram.com/...",
            "social_context": null,
            "username": "another_adventure_gram"
          }
        },
        "caption_is_edited": false,
        "client_cache_key": "NDAxNzU5MDIzNjE3MjU0OTIyNw==.3",
        "clips_attribution_info": null,
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [],
        "comment_count": 16129,
        "commenting_disabled_for_viewer": null,
        "comments_disabled": null,
        "dominant_color": null,
        "facepile_top_likers": null,
        "fb_like_count": null,
        "fb_play_count": null,
        "filter_type": 0,
        "fundraiser_tag": {
          "beneficiary_name": null,
          "beneficiary_username": null,
          "can_viewer_donate": null,
          "can_viewer_remove_fundraiser_tag": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_owner_username": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "is_media_owner_fundraiser_owner": null,
          "progress_str": null,
          "show_fundraiser_owner_attribution": null,
          "thumbnail_display_url": null
        },
        "gizmo_content_url": null,
        "has_audio": true,
        "has_liked": false,
        "hide_view_all_comment_entrypoint": true,
        "media_notes": {
          "items": []
        },
        "media_repost_count": 254587,
        "horizon_attribution_info": null,
        "igtv_series_info": null,
        "igtv_shopping_info": null,
        "collection_media": null,
        "invited_coauthor_producers": [],
        "is_artist_pick": null,
        "is_fb_only": null,
        "is_in_profile_grid": false,
        "is_internal_only": null,
        "is_post_live": null,
        "is_interactive_content": null,
        "is_post_live_clips_media": false,
        "is_social_ufi_disabled": false,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "like_count": 3746629,
        "share_count_disabled": false,
        "snippets_attribution_info": null,
        "music_metadata": null,
        "organic_cta_type": null,
        "original_media_has_visual_reply_media": false,
        "photo_of_you": null,
        "product_tags": null,
        "profile_grid_control_enabled": false,
        "reshare_count": 2422158,
        "floating_context_items": [],
        "shop_routing_user_id": null,
        "should_request_ads": false,
        "social_context": [],
        "sponsor_tags": null,
        "story_notify_me_stickers": null,
        "story_polls": null,
        "story_prompts": null,
        "story_sliders": null,
        "subscription_media_visibility": null,
        "byoa_langs": null,
        "snippets_overlays": null,
        "title": null,
        "usertags": null,
        "video_subtitles_status": null,
        "visual_comment_reply_sticker_info": null,
        "top_likers": [],
        "related_ads_pivots_media_info": "HANDLED_BY_ASYNC_RAP_ELIGIBILITY",
        "is_eligible_for_shoppable_everything": null,
        "visual_replies_info": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_by_sponsor": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "can_reply": null,
        "can_viewer_reshare": true,
        "can_viewer_save": true,
        "clips_tab_pinned_user_ids": [],
        "clips_trial": null,
        "comment_inform_treatment": {
          "should_have_inform_treatment": false,
          "text": ""
        },
        "comment_likes_enabled": true,
        "creative_config": null,
        "crosspost_metadata": {
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "cta_rendering_config": {
          "multiple_cta_style": null,
          "primary_cta_type": "NONE",
          "primary_cta": {
            "cta_type": null,
            "enable_swap_for_cdd": true,
            "enable_swap_for_rap": false
          },
          "secondary_cta_type": null,
          "secondary_cta": null
        },
        "deleted_reason": 0,
        "enable_media_notes_production": true,
        "enable_waist": true,
        "explore_hide_comments": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "ai_label_info": null,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "has_more_comments": true,
        "has_reshares": null,
        "has_shared_to_fb": 0,
        "has_viewer_saved": null,
        "ig_media_sharing_disabled": false,
        "inventory_source": null,
        "media_reposter_bottomsheet_enabled": false,
        "media_ui_attributions_data": [],
        "mezql_token": "",
        "open_carousel_show_follow_button": null,
        "open_carousel_submission_state": null,
        "wearable_attribution_info": null,
        "is_comments_gif_composer_enabled": true,
        "is_photo_comments_composer_enabled_for_author": true,
        "is_currently_promoting_by_sponsor": null,
        "is_organic_product_tagging_eligible": true,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_shared_from_basel": null,
        "is_third_party_downloads_eligible": true,
        "lat": null,
        "lng": null,
        "location": null,
        "mashup_info": null,
        "max_num_visible_preview_comments": 2,
        "media_appreciation_settings": null,
        "media_attributions_data": [],
        "media_cropping_info": null,
        "media_notice": null,
        "preview": null,
        "sharing_friction_info": {
          "should_have_sharing_friction": false
        },
        "subscribe_cta_visible": false,
        "thumbnails": null,
        "clips_captions": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "sticker_translations_enabled": null,
        "upcoming_event": null,
        "view_state_item_type": 128,
        "is_eligible_for_visual_discovery": null,
        "visual_discovery_ineligibility_reason": null,
        "voice_translations_consumption_data": null,
        "xpost_deny_reason": null
      }
    ],
    "more_available": true
  },
  "next_page_id": "3bc5348f6ce056d308cdccf94d3c02c59015da0caacfaeeba86b1a9ccec5cdc3"
}
```

</details>

---

### GET /g2/location/by/id

Location details via mobile GraphQL — replaces /v1/location/by/id,
where Instagram stopped returning lat/lng. Returns a Location object.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Id |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/location/by/id?id=213131048"
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/location/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "213131048"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/location/by/id?id=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "name": "Berlin, Germany",
  "lat": 52.518391,
  "lng": 13.401251,
  "category": "Region",
  "description": "Berlin is the capital and the largest city of Germany as well as one of its 16 constituent states. With a population of approximately 3.7 million, Berlin is the second most populous city proper in the European Union and the seventh most populous urban area in the European Union. Located in northeastern Germany on the banks of the rivers Spree and Havel, it is the centre of the Berlin-Brandenburg Metropolitan Region, which has roughly 6 million residents from more than 180 nations. Due to its location in the European Plain, Berlin is influenced by a temperate seasonal climate. Around one-third of the city's area is composed of forests, parks, gardens, rivers, canals and lakes.First documented in the 13th century and situated at the crossing of two important historic trade routes, Berlin became the capital of the Margraviate of Brandenburg, the Kingdom of Prussia (1701–1918), the German Empire (1871–1918), the Weimar Republic (1919–1933) and the Third Reich (1933–1945). Berlin in the 1920s was the third largest municipality in the world. After World War II and its subsequent occupation by the victorious countries, the city was divided; East Berlin was declared capital of East Germany, while West Berlin became a de facto West German exclave, surrounded by the Berlin Wall (1961–1989) and East German territory. Following German reunification in 1990, Berlin once again became the capital of all of Germany.",
  "thumbnail_url": null,
  "external_id": "111175118906315",
  "external_id_source": "facebook_places",
  "pk": "213131048"
}
```

</details>

---

### GET /g2/location/web/by/id

Web detail alternative with category, coordinates, media count and hours.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `location_id` | string | Yes | Location Id |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/location/web/by/id?location_id=213131048"
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/location/web/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"location_id": "213131048"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/location/web/by/id?location_id=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "xdt_location_get_web_info": {
      "native_location_data": {
        "location_info": {
          "name": "Berlin, Germany",
          "phone": "",
          "category": "Region",
          "media_count": 34256381,
          "price_range": 4,
          "lat": 52.518391,
          "lng": 13.401251,
          "slug": "berlin-germany",
          "location_id": "213131048",
          "location_address": "",
          "location_city": "",
          "location_zip": "",
          "ig_business": {
            "profile": null
          },
          "hours": {
            "status": ""
          }
        }
      }
    }
  },
  "extensions": {
    "server_metadata": {
      "request_start_time_ms": 1794577636210,
      "time_at_flush_ms": 1794577636276
    },
    "is_final": true
  }
}
```

</details>

---

### GET /g2/media/comments

Web alternative to `/gql/comments/chunk` with its own raw envelope.

Pass `next_page_id` as `page_id`. The raw response preserves Relay edges,
`page_info`, partial rows, and `geoblocked_comment_notices`. Serving-viewer
data is omitted. This is not a drop-in replacement for the old route's
extracted `[comments, cursor]` response. Returns a list of Comment objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `media_id` | string | Yes | Media Id |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/media/comments?media_id=3691011991037807194"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/media/comments",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"media_id": "3691011991037807194"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/media/comments?media_id=3691011991037807194",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "data": {
      "xdt_api__v1__media__media_id__comments__connection": {
        "edges": [
          {
            "node": {
              "user": {
                "is_verified": false,
                "id": "61543808840",
                "pk": "61543808840",
                "is_unpublished": false,
                "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
                "username": "invertedblonde",
                "fbid_v2": "17841461465212976"
              },
              "pk": "18089917000760064",
              "created_at": 1764825251,
              "is_covered": false,
              "child_comment_count": 0,
              "restricted_status": null,
              "has_translation": null,
              "has_liked_comment": false,
              "text": "You guys had 4 options 😅 why not go to Bangkok then Japan?",
              "giphy_media_info": null,
              "is_edited": false,
              "parent_comment_id": null,
              "fallback_user_info": null,
              "comment_like_count": 0,
              "__typename": "XDTCommentDict"
            },
            "cursor": ""
          },
          {
            "node": {
              "user": {
                "is_verified": false,
                "id": "350489866",
                "pk": "350489866",
                "is_unpublished": false,
                "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
                "username": "leibautistaaa",
                "fbid_v2": "17841400775985476"
              },
              "pk": "18085319191822686",
              "created_at": 1762598696,
              "is_covered": false,
              "child_comment_count": 0,
              "restricted_status": null,
              "has_translation": null,
              "has_liked_comment": false,
              "text": "Wow this asian family doesn’t have land disputes 💕",
              "giphy_media_info": null,
              "is_edited": false,
              "parent_comment_id": null,
              "fallback_user_info": null,
              "comment_like_count": 0,
              "__typename": "XDTCommentDict"
            },
            "cursor": ""
          },
          {
            "node": {
              "user": {
                "is_verified": true,
                "id": "5537272874",
                "pk": "5537272874",
                "is_unpublished": false,
                "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
                "username": "cj_kyutiiee",
                "fbid_v2": "17841405546222159"
              },
              "pk": "18534250249002012",
              "created_at": 1761928023,
              "is_covered": false,
              "child_comment_count": 0,
              "restricted_status": null,
              "has_translation": null,
              "has_liked_comment": false,
              "text": "Yeheyyyyy",
              "giphy_media_info": null,
              "is_edited": false,
              "parent_comment_id": null,
              "fallback_user_info": null,
              "comment_like_count": 0,
              "__typename": "XDTCommentDict"
            },
            "cursor": ""
          }
        ],
        "geoblocked_comment_notices": [],
        "page_info": {
          "end_cursor": "{\"cached_comments_cursor\":\"18046146425353020\",\"bifilter_token\":\"GgYYgQEAiPuCTQVDQAAAu9gEr0RAAF4BFIKAQEAAHBxFas3YQQCWg-6QDZg_AC7cidO-a0AASOG7jtqRPwBXA2kjkgZBAFZkzRPtOkEAk8T8D70eQABUaLPE6n1BADbL6mxX-UAAYPzsVdDZPwBryoIC7jRAAHijp6aQgz8AW8cukNtNQAAA\"}",
          "has_next_page": true,
          "start_cursor": null,
          "has_previous_page": false
        }
      }
    },
    "extensions": {
      "server_metadata": {
        "request_start_time_ms": 1794577633087,
        "time_at_flush_ms": 1794577633925
      },
      "is_final": true
    }
  },
  "next_page_id": "{\"cached_comments_cursor\":\"18046146425353020\",\"bifilter_token\":\"GgYYgQEAiPuCTQVDQAAAu9gEr0RAAF4BFIKAQEAAHBxFas3YQQCWg-6QDZg_AC7cidO-a0AASOG7jtqRPwBXA2kjkgZBAFZkzRPtOkEAk8T8D70eQABUaLPE6n1BADbL6mxX-UAAYPzsVdDZPwBryoIC7jRAAHijp6aQgz8AW8cukNtNQAAA\"}"
}
```

</details>

---

### GET /g2/user/clips

Web alternative to /gql/user/clips with its own raw envelope and cursor.

Pass next_page_id as page_id. Serving-viewer data is omitted.
Media items are reduced web profile cards (about 30-40 fields instead of
~180 in the mobile route); video_versions and other video data may be
missing. Not a drop-in replacement: JSON layout and cursor differ. Returns a list of Media objects (Reels).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `count` | integer | No | Requested page size; Instagram currently returns at most 12 |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/clips?user_id=787132"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/clips",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/clips?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "data": {
      "fetch__XDTUserDict": {
        "clips_connection": {
          "edges": [
            {
              "node": {
                "media": {
                  "pk": "4010760174779391973",
                  "id": "4010760174779391973_787132",
                  "code": "DepFSEJAl_l",
                  "media_overlay_info": null,
                  "carousel_media": null,
                  "boosted_status": null,
                  "boost_unavailable_identifier": null,
                  "boost_unavailable_reason": null,
                  "user": {
                    "pk": "787132",
                    "id": "787132",
                    "aigm_account_label_info": {
                      "attribution_label_text": null,
                      "is_auto_detected": false,
                      "is_enabled": false,
                      "is_manually_enabled": false
                    }
                  },
                  "product_type": "clips",
                  "play_count": 663521,
                  "view_count": null,
                  "like_and_view_counts_disabled": false,
                  "comment_count": 125,
                  "like_count": 24858,
                  "audience": null,
                  "clips_tab_pinned_user_ids": [],
                  "media_type": 2,
                  "image_versions2": {
                    "candidates": [
                      {
                        "height": 1920,
                        "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                        "width": 1080
                      },
                      {
                        "height": 1280,
                        "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                        "width": 720
                      },
                      {
                        "height": 1138,
                        "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                        "width": 640
                      }
                    ]
                  },
                  "preview": null,
                  "original_height": 1920,
                  "original_width": 1080,
                  "ai_interactive_embodiment_attachment_style_info": null,
                  "coauthor_producers": [],
                  "is_fb_only": null,
                  "is_internal_only": null,
                  "longform_clip_metadata": null
                },
                "__typename": "XDTClipsItemDict"
              },
              "cursor": null
            },
            {
              "node": {
                "media": {
                  "pk": "4010699181656359497",
                  "id": "4010699181656359497_787132",
                  "code": "Deo3af3k8JJ",
                  "media_overlay_info": null,
                  "carousel_media": null,
                  "boosted_status": null,
                  "boost_unavailable_identifier": null,
                  "boost_unavailable_reason": null,
                  "user": {
                    "pk": "787132",
                    "id": "787132",
                    "aigm_account_label_info": {
                      "attribution_label_text": null,
                      "is_auto_detected": false,
                      "is_enabled": false,
                      "is_manually_enabled": false
                    }
                  },
                  "product_type": "clips",
                  "play_count": 1514216,
                  "view_count": null,
                  "like_and_view_counts_disabled": false,
                  "comment_count": 148,
                  "like_count": 23511,
                  "audience": null,
                  "clips_tab_pinned_user_ids": [],
                  "media_type": 2,
                  "image_versions2": {
                    "candidates": [
                      {
                        "height": 1920,
                        "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                        "width": 1080
                      },
                      {
                        "height": 1280,
                        "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                        "width": 720
                      },
                      {
                        "height": 1138,
                        "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                        "width": 640
                      }
                    ]
                  },
                  "preview": null,
                  "original_height": 1920,
                  "original_width": 1080,
                  "ai_interactive_embodiment_attachment_style_info": null,
                  "coauthor_producers": [
                    {
                      "aigm_account_label_info": {
                        "is_enabled": false
                      },
                      "id": "261033067"
                    },
                    {
                      "aigm_account_label_info": {
                        "is_enabled": false
                      },
                      "id": "29855986039"
                    }
                  ],
                  "is_fb_only": null,
                  "is_internal_only": null,
                  "longform_clip_metadata": null
                },
                "__typename": "XDTClipsItemDict"
              },
              "cursor": null
            },
            {
              "node": {
                "media": {
                  "pk": "4010575920053202801",
                  "id": "4010575920053202801_787132",
                  "code": "DeobYzjga9x",
                  "media_overlay_info": null,
                  "carousel_media": null,
                  "boosted_status": null,
                  "boost_unavailable_identifier": null,
                  "boost_unavailable_reason": null,
                  "user": {
                    "pk": "787132",
                    "id": "787132",
                    "aigm_account_label_info": {
                      "attribution_label_text": null,
                      "is_auto_detected": false,
                      "is_enabled": false,
                      "is_manually_enabled": false
                    }
                  },
                  "product_type": "clips",
                  "play_count": 2583689,
                  "view_count": null,
                  "like_and_view_counts_disabled": false,
                  "comment_count": 822,
                  "like_count": 270125,
                  "audience": null,
                  "clips_tab_pinned_user_ids": [],
                  "media_type": 2,
                  "image_versions2": {
                    "candidates": [
                      {
                        "height": 1920,
                        "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                        "width": 1080
                      },
                      {
                        "height": 1280,
                        "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                        "width": 720
                      },
                      {
                        "height": 1138,
                        "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                        "width": 640
                      }
                    ]
                  },
                  "preview": null,
                  "original_height": 1920,
                  "original_width": 1080,
                  "ai_interactive_embodiment_attachment_style_info": null,
                  "coauthor_producers": [],
                  "is_fb_only": null,
                  "is_internal_only": null,
                  "longform_clip_metadata": null
                },
                "__typename": "XDTClipsItemDict"
              },
              "cursor": null
            }
          ],
          "page_info": {
            "end_cursor": "AQHTHVPqacyweVDYabtrDrQkBe2g2sbYpJvojCwMQseUxWZfZly4v8ZTFWtCzsKoUzTsgdEvWs_-g5s6wvjaF9V4eQ",
            "has_next_page": true
          }
        },
        "id": "787132"
      }
    },
    "extensions": {
      "server_metadata": {
        "request_start_time_ms": 1792408760141,
        "time_at_flush_ms": 1792408760553
      },
      "is_final": true
    }
  },
  "next_page_id": "AQHTHVPqacyweVDYabtrDrQkBe2g2sbYpJvojCwMQseUxWZfZly4v8ZTFWtCzsKoUzTsgdEvWs_-g5s6wvjaF9V4eQ"
}
```

</details>

---

### GET /g2/user/followers

Get part (one page) of followers users with cursor. Returns a list of User objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/followers?user_id=787132"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/followers",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/followers?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "__typename": "XDTUserDict",
        "strong_id__": "43714748721",
        "id": "43714748721",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841443821634343",
        "full_name": "",
        "has_anonymous_profile_picture": true,
        "interop_messaging_user_fbid": null,
        "is_private": true,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "43714748721",
        "profile_pic_id": null,
        "profile_pic_url": "https://scontent-phx1-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "shruti_pvttttttt",
        "all_media_count": null
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "60997697028",
        "id": "60997697028",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841460990844712",
        "full_name": "자살",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": true,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "60997697028",
        "profile_pic_id": "3860713229006140436_60997697028",
        "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "sisforspiderman",
        "all_media_count": null
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "39562800177",
        "id": "39562800177",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841439365335350",
        "full_name": "Zoran Pirel",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "39562800177",
        "profile_pic_id": "3868362992077388192_39562800177",
        "profile_pic_url": "https://scontent-lax3-2.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "zpirel2026",
        "all_media_count": null
      }
    ],
    "next_max_id": null,
    "should_limit_list_of_followers": true
  },
  "next_page_id": null
}
```

</details>

---

### GET /g2/user/followers/search

Search among followers of a user, the way the Instagram app does it.

Returns one page of followers whose username or full name matches `query`;
pass `next_page_id` back as `page_id` for the next page. Replaces the older
`/v1/user/search/followers`.

If a whole username is not found, search by a part of it without the
leading and trailing `.` and `_` (for `_.john.doe._` search `john`):
Instagram can return nothing for such a username even when that account
is a follower. Returns a list of User objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `query` | string | Yes | Part of a username or full name; drop `.` and `_` at the edges |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/followers/search?user_id=787132&query=john"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/followers/search",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132", "query": "john"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/followers/search?user_id=787132&query=john",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "__typename": "XDTUserDict",
        "strong_id__": "49544204912",
        "id": "49544204912",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841449587373025",
        "full_name": "Meriem _:)",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": true,
        "unseen_count": null,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "4029020125831213263_49544204912",
        "profile_pic_url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-19/901924444_18059954342652913_3817044632386336957_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDgwLmMyIn0&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_cat=101&_nc_oc=Q6cZ2gEv0emd5brLxJzfo9CIPrtHaV2RvKvCpQeWY8Srq4JtMwrIth9LLwy09kENQ8XYVpg&_nc_ohc=YksxbNDK9f8Q7kNvwElm81w&_nc_gid=UZCHTABrAEHGZR7nB_UkMg&edm=AIfao94BAAAA&ccb=7-5&ig_cache_key=GFxGwjXx60DLbilAAL34Mp3e3fg0bmNDAQAB1501500j-ccb7-5&_nc_ct=RQAsPBUCFQIAAAA&oh=00_AQSmR9oIYQMDiJrWpPphWYiGnUOpHsHICpBRPhV5eU7s0A&oe=6AFCF6DD&_nc_sid=9f8d40",
        "reel_auto_archive": null,
        "username": "momo_riem"
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "26179867254",
        "id": "26179867254",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841426257622483",
        "full_name": "David Chávez",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": true,
        "unseen_count": null,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "3994778359193177898_26179867254",
        "profile_pic_url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-19/825322338_18121295902875255_3473450530175243192_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDgwLmMyIn0&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_cat=103&_nc_oc=Q6cZ2gEv0emd5brLxJzfo9CIPrtHaV2RvKvCpQeWY8Srq4JtMwrIth9LLwy09kENQ8XYVpg&_nc_ohc=NjW5sJA-6DEQ7kNvwH0uJPa&_nc_gid=UZCHTABrAEHGZR7nB_UkMg&edm=AIfao94BAAAA&ccb=7-5&ig_cache_key=GGJrMTF3Hin9OGFAALjT-KPaLDQwbmNDAQAB1501500j-ccb7-5&_nc_ct=RQAsPBUCFQIAAAA&oh=00_AQThHfb_LmCIOIUE9W2GYPfW0p0QWxdM9wk7el-5Vl9UnQ&oe=6AFCCD97&_nc_sid=9f8d40",
        "reel_auto_archive": null,
        "username": "itsdave.chavsz"
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "61789417933",
        "id": "61789417933",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841461738003677",
        "full_name": "Cole Elliott",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "unseen_count": null,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "3997229964575665827_61789417933",
        "profile_pic_url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-19/829842653_17990358930057934_3075412119551360650_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDgwLmMyIn0&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_cat=110&_nc_oc=Q6cZ2gEv0emd5brLxJzfo9CIPrtHaV2RvKvCpQeWY8Srq4JtMwrIth9LLwy09kENQ8XYVpg&_nc_ohc=3CCCo8gAaBsQ7kNvwH-OVJX&_nc_gid=UZCHTABrAEHGZR7nB_UkMg&edm=AIfao94BAAAA&ccb=7-5&ig_cache_key=GN1kdjHOamjZIuo-AIo_yksHD64qbmNDAQAB1501500j-ccb7-5&_nc_ct=RQAsPBUCFQIAAAA&oh=00_AQRJBqKDfG_xOc4e7QxhO5P1_WEOtLfHT-9WQb2FxkqGHw&oe=6AFCE594&_nc_sid=9f8d40",
        "reel_auto_archive": null,
        "username": "cole.elliott22"
      }
    ],
    "next_max_id": null,
    "should_limit_list_of_followers": true
  },
  "next_page_id": null
}
```

</details>

---

### GET /g2/user/following

Get part (one page) of following users with cursor. Returns a list of User objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/following?user_id=787132"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/following",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/following?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "__typename": "XDTUserDict",
        "strong_id__": "14331657700",
        "id": "14331657700",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841414211021457",
        "full_name": "ナショナルジオグラフィック日本版",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "14331657700",
        "profile_pic_id": "2073867961613189688_14331657700",
        "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "natgeomagjp",
        "all_media_count": null
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "8958735",
        "id": "8958735",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841401882050139",
        "full_name": "Christie Hemm Klok",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "is_verified": true,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "8958735",
        "profile_pic_id": "3354861487016662033_8958735",
        "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "christiehemmklok",
        "all_media_count": null
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "12802178",
        "id": "12802178",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841400065340200",
        "full_name": "Stephanie Mei-Ling",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "is_verified": true,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "12802178",
        "profile_pic_id": "3274170007750843044_12802178",
        "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "stephaniemeiling",
        "all_media_count": null
      }
    ],
    "next_max_id": "25",
    "has_more": true
  },
  "next_page_id": "25"
}
```

</details>

---

### GET /g2/user/following/search

Search among accounts a user follows, the way the Instagram app does it.

Returns one page of following users whose username or full name matches
`query`; pass `next_page_id` back as `page_id` for the next page. Replaces
the older `/v1/user/search/following`.

If a whole username is not found, search by a part of it without the
leading and trailing `.` and `_` (for `_.john.doe._` search `john`):
Instagram can return nothing for such a username even when the user
follows that account. Returns a list of User objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `query` | string | Yes | Part of a username or full name; drop `.` and `_` at the edges |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/following/search?user_id=787132&query=a"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/following/search",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132", "query": "a"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/following/search?user_id=787132&query=a",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "__typename": "XDTUserDict",
        "strong_id__": "259925762",
        "id": "259925762",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841400652864061",
        "full_name": "Alia Bhatt 💛",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": "114150153309456",
        "is_private": false,
        "unseen_count": 0,
        "is_verified": true,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "4023063307938398761_259925762",
        "profile_pic_url": "https://scontent-sea5-2.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "aliaabhatt",
        "profile_update_info": []
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "1029649300",
        "id": "1029649300",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841400519016088",
        "full_name": "National Geographic Animals",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": "122600375795297",
        "is_private": false,
        "unseen_count": 0,
        "is_verified": true,
        "1llatest_reel_media": 1794495620,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "3887347951911616032_1029649300",
        "profile_pic_url": "https://scontent-sea5-2.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "natgeoanimals",
        "profile_update_info": []
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "225429667",
        "id": "225429667",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841400650013522",
        "full_name": "Joel Sartore- Photo Ark",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": "119370942783436",
        "is_private": false,
        "unseen_count": 0,
        "is_verified": true,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": null,
        "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "joelsartore",
        "profile_update_info": []
      }
    ],
    "next_max_id": "25",
    "has_more": true
  },
  "next_page_id": "25"
}
```

</details>

---

### GET /g2/user/medias

Get part (one page) of user medias. Returns a list of Media objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `next_page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `flat` | boolean | No | Flat |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/medias?user_id=787132"
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/medias",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/medias?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "is_fulfilled__(name:\"XDTProfileFeedDict\")": true,
    "pinned_profile_grid_items_ids": "",
    "profile_grid_items_cursor": "QVFCbGVKc0Nkc2NkVE5rUHZhbXZVWHluMnUxTGdmTkRaWS1Jb3N0bDZTbDdxbGRma0FIVkxtQWdYUDhJNTZMZ0EzXzE3LXhnR1VMTV9oU2MzQWNoekdTZw==",
    "more_available": true,
    "next_max_id": "3930350924921293024",
    "num_results": 9,
    "auto_load_more_enabled": true,
    "items": [
      {
        "__typename": "XDTMediaDict",
        "strong_id__": "3920738671208852726_787132",
        "id": "3920738671208852726_787132",
        "is_fulfilled__(name:\"XDTMediaDict\")": true,
        "is_unseen_by_viewer": false,
        "carousel_media_count": null,
        "carousel_media": null,
        "content_views_count": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "width": 640
            }
          },
          "candidates": [
            {
              "estimated_scans_sizes": [
                19047,
                38095,
                57143
              ],
              "height": 1333,
              "scans_profile": "e35",
              "url": "https://scontent-dfw5-2.cdninstagram.com/...",
              "width": 750
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 197,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_width": 1500,
              "1fthumbnail_duration": 1.0384761905,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "1fvideo_length": 109.04
            }
          }
        },
        "media_cropping_info": null,
        "media_type": 2,
        "original_height": 1920,
        "original_width": 1080,
        "profile_grid_thumbnail_fitting_style": "UNSET",
        "product_type": "clips",
        "timeline_pinned_user_ids": [
          "18091046",
          "379895100",
          "787132"
        ],
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "account_type": 2,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_referral_eligible": null,
            "is_fan_club_gifting_eligible": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "has_onboarded_to_text_post_app": null,
          "interop_messaging_user_fbid": "113671860027320",
          "is_active_on_text_post_app": true,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "liked_clips_count": null,
          "profile_pic_id": "3887353266858160741_787132",
          "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "third_party_downloads_enabled": 2,
          "transparency_product_enabled": false,
          "username": "natgeo"
        },
        "1ltaken_at": 1781625607,
        "media_ui_attributions_data": [],
        "linked_media_data": null,
        "linked_media_playlist_data": null,
        "is_eligible_for_shoppable_everything": null,
        "related_ads_pivots_media_info": "USER_NOT_IN_TEST_GROUP",
        "injected": null,
        "1lbrs_severity": 80,
        "ai_interactive_embodiment_attachment_style_info": null,
        "channel_tag_data": null,
        "story_prompts": null,
        "carousel_media_pending_post_count": null,
        "main_feed_carousel_starting_media_id": null,
        "1ftallest_media_aspect_ratio": null,
        "open_to_public_submission_description_text": null,
        "is_dismiss_pending_media_banner": null,
        "is_early_access_reel": false,
        "save_count": 17473,
        "enable_waist": true,
        "open_carousel_submission_state": null,
        "all_previous_submitters": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "ai_label_info": null,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMjc3NmZhZTgwNWExNDE5MThiZjQ4NTA0NWM3MzMyMDgzOTIwNzM4NjcxMjA4ODUyNzI2Iiwic2VydmVyX3Rva2VuIjoiMTc4MzAxMjE2OTIyN3wzOTIwNzM4NjcxMjA4ODUyNzI2fDE3NDcwMjk4MTc5fGQ1MzU4YjU3ODdhMWIyNDMxNDdhMDkwOGNlN2E2ZWRiYjRmYjZjMDE5OTRmOTNhYTFlNmJlMzNjZTFlNjhiZDUifSwic2lnbmF0dXJlIjoiIn0=",
        "wearable_attribution_info": null,
        "accessibility_caption": null,
        "are_remixes_crosspostable": true,
        "crosspost": null,
        "crosspost_metadata": {
          "fb_crosspost_deeplink_profile_id": null,
          "fb_crosspost_fbid": null,
          "is_feedback_aggregated": null,
          "is_feed_feedback_aggregated": null,
          "th_unified_feedback_row_tap_target_url": null,
          "unified_feedback_enabled": null,
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "cta_rendering_config": {
          "multiple_cta_style": null,
          "primary_cta_type": "NONE",
          "primary_cta": {
            "cta_type": null,
            "enable_swap_for_cdd": true,
            "enable_swap_for_rap": false
          },
          "secondary_cta_type": null,
          "secondary_cta": null
        },
        "attribution_content_url": null,
        "audience": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "original_media_has_visual_reply_media": false,
        "like_and_view_counts_disabled": false,
        "share_count_disabled": false,
        "code": "DZpQwxqimz2",
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [
          {
            "__typename": "XDTUserDict",
            "strong_id__": "191074609",
            "id": "191074609",
            "full_name": "Hulu",
            "is_private": false,
            "is_verified": true,
            "profile_pic_id": "3756416250542097738_191074609",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "username": "hulu",
            "user_activation_info": {
              "activation_type": null
            }
          },
          {
            "__typename": "XDTUserDict",
            "strong_id__": "18091046",
            "id": "18091046",
            "full_name": "National Geographic TV",
            "is_private": false,
            "is_verified": true,
            "profile_pic_id": "3887340006734059597_18091046",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "username": "natgeotv",
            "user_activation_info": {
              "activation_type": null
            }
          },
          {
            "__typename": "XDTUserDict",
            "strong_id__": "379895100",
            "id": "379895100",
            "full_name": "National Geographic History",
            "is_private": false,
            "is_verified": true,
            "profile_pic_id": "3887344599689968079_379895100",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "username": "natgeohistory",
            "user_activation_info": {
              "activation_type": null
            }
          }
        ],
        "invited_coauthor_producers": [],
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "18048063437557840",
          "pk": "18048063437557840",
          "bit_flags": 0,
          "content_type": "comment",
          "1lcreated_at": 1781625610,
          "1lcreated_at_utc": 1781625610,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "has_translation": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "3920738671208852726",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "There's more to the story of Pompeii than just destruction. Join Tom Hiddleston as he traces the stories of those who experienced the eruption and those who survived.\n\n#PompeiiOutOfTime with @twhiddleston premieres July 22 on @NatGeoTV. Streaming on @DisneyPlus and @hulu.",
          "text_translation": "There's more to the story of Pompeii than just destruction. Join Tom Hiddleston as he traces the stories of those who experienced the eruption and those who survived. \n\n #PompeiiOutOfTime with @twhiddleston premieres July 22 on @NatGeoTV. Streaming on @DisneyPlus and @hulu.",
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "787132",
            "id": "787132",
            "username": "natgeo",
            "full_name": "National Geographic",
            "is_private": false,
            "1fcoeff_weight": null,
            "social_context": null,
            "is_active": null,
            "is_verified": true,
            "profile_pic_id": "3887353266858160741_787132",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "has_onboarded_to_text_post_app": null,
            "follower_count": 269145394,
            "fbid_v2": "17841400573960012"
          }
        },
        "caption_add_on": null,
        "caption_is_edited": false,
        "carousel_last_edited_at": null,
        "community_notes_info": {
          "has_viewer_submitted_note": false,
          "note_submission_disabled": false,
          "enable_submission_friction": false,
          "is_eligible_for_request_a_note": true
        },
        "can_modify_carousel": null,
        "can_viewer_save": true,
        "can_viewer_reshare": true,
        "eligible_insights_entrypoints": "NONE",
        "is_eligible_for_redesigned_insights": null,
        "has_liked": false,
        "top_likers": [],
        "facepile_top_likers": null,
        "floating_context_items": [],
        "social_context": [],
        "is_comments_gif_composer_enabled": false,
        "is_photo_comments_composer_enabled_for_author": false,
        "is_currently_promoting_by_sponsor": null,
        "is_cutout_sticker_allowed": false,
        "is_reuse_allowed": false,
        "is_post_live_clips_media": false,
        "is_quiet_post": false,
        "is_shared_from_basel": null,
        "media_attributions_data": [],
        "igbio_product": null,
        "location": null,
        "play_count": 4438023,
        "like_count": 127476,
        "client_cache_key": "MzkyMDczODY3MTIwODg1MjcyNg==.3",
        "filter_type": 0,
        "can_viewer_add_media_to_grid": null,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "subscribe_cta_visible": false,
        "video_subtitles_locale": null,
        "translated_video_subtitles": null,
        "byoa_langs": null,
        "video_sticker_locales": [],
        "sticker_translations_enabled": null,
        "original_lang_for_translations": "en",
        "is_eligible_for_autodub": false,
        "is_eligible_for_autodub_upsell": false,
        "clips_captions": null,
        "snippets_overlays": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "should_request_ads": false,
        "is_paid_partnership": false,
        "sponsor_tags": null,
        "clips_tab_pinned_user_ids": [],
        "is_in_profile_grid": false,
        "profile_grid_control_enabled": false,
        "fundraiser_tag": {
          "beneficiary_username": null,
          "beneficiary_name": null,
          "can_viewer_donate": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "has_standalone_fundraiser": false,
          "progress_str": null,
          "thumbnail_display_url": null,
          "is_media_owner_fundraiser_owner": null,
          "fundraiser_owner_username": null,
          "show_fundraiser_owner_attribution": null,
          "can_viewer_remove_fundraiser_tag": null
        },
        "comment_likes_enabled": true,
        "comments_disabled": null,
        "creative_config": null,
        "max_num_visible_preview_comments": 2,
        "has_more_comments": true,
        "has_tagged_users": true,
        "fb_user_tags": {
          "in": []
        },
        "has_reshares": null,
        "preview": null,
        "product_collection_tag": null,
        "product_suggestions": null,
        "product_tags": null,
        "photo_of_you": false,
        "is_organic_product_tagging_eligible": true,
        "media_notice": null,
        "media_overlay_info": null,
        "is_fb_only": null,
        "is_artist_pick": false,
        "can_see_insights_as_brand": false,
        "comment_count": 1038,
        "comment_inform_treatment": {
          "action_type": null,
          "should_have_inform_treatment": false,
          "text": "",
          "url": null
        },
        "can_view_more_preview_comments": false,
        "hide_view_all_comment_entrypoint": true,
        "is_third_party_downloads_eligible": false,
        "ig_media_sharing_disabled": false,
        "has_viewer_saved": null,
        "number_of_qualities": 8,
        "is_dash_eligible": 1,
        "upcoming_event": null,
        "usertags": null,
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "video_versions": [
          {
            "url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "type": 101,
            "width": 720,
            "height": 1280
          }
        ],
        "1fvideo_duration": 109.0559997559,
        "1fvideo_subtitles_confidence": null,
        "video_subtitles_enabled": false,
        "video_subtitles_generated": null,
        "video_subtitles_status": null,
        "video_subtitles_uri": null,
        "visibility": null,
        "view_count": null,
        "visual_comment_reply_sticker_info": null,
        "visual_replies_info": null,
        "xpost_deny_reason": null,
        "xpost_deny_reason_enum": null,
        "threads_xpost_deny_reason": null,
        "has_audio": true,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "reshare_count": 35812,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_post_live": null,
        "deleted_reason": 0,
        "has_shared_to_fb": 0,
        "dominant_color": null,
        "music_metadata": null,
        "fb_comment_count": null,
        "fb_like_count": null,
        "fb_play_count": null,
        "ig_play_count": 4438023,
        "autodub_status": null,
        "snippets_attribution_info": null,
        "mashup_info": null,
        "enable_media_notes_production": true,
        "media_repost_count": 3514,
        "media_reposter_bottomsheet_enabled": false,
        "media_ui_attributions_data_v2": [],
        "media_notes": {
          "items": []
        },
        "voice_translations_consumption_data": null,
        "clips_attribution_info": null,
        "mv_link": null,
        "mv_link_info": null,
        "shimmed_mv_link": null,
        "pk": "3920738671208852726",
        "owner": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "account_type": 2,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_referral_eligible": null,
            "is_fan_club_gifting_eligible": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "has_onboarded_to_text_post_app": null,
          "interop_messaging_user_fbid": "113671860027320",
          "is_active_on_text_post_app": true,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "liked_clips_count": null,
          "profile_pic_id": "3887353266858160741_787132",
          "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "third_party_downloads_enabled": 2,
          "transparency_product_enabled": false,
          "username": "natgeo"
        }
      },
      {
        "__typename": "XDTMediaDict",
        "strong_id__": "3900557621921709539_787132",
        "id": "3900557621921709539_787132",
        "is_fulfilled__(name:\"XDTMediaDict\")": true,
        "is_unseen_by_viewer": false,
        "carousel_media_count": null,
        "carousel_media": null,
        "content_views_count": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-dfw6-1.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-dfw6-1.cdninstagram.com/...",
              "width": 640
            }
          },
          "candidates": [
            {
              "estimated_scans_sizes": [
                20673,
                41346,
                62019
              ],
              "height": 1333,
              "scans_profile": "e35",
              "url": "https://scontent-dfw5-1.cdninstagram.com/...",
              "width": 750
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 313,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_width": 1500,
              "1fthumbnail_duration": 0.8512857143,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "1fvideo_length": 89.385
            }
          }
        },
        "media_cropping_info": null,
        "media_type": 2,
        "original_height": 1920,
        "original_width": 1080,
        "profile_grid_thumbnail_fitting_style": "UNSET",
        "product_type": "clips",
        "timeline_pinned_user_ids": [
          "257220481",
          "23947096",
          "787132"
        ],
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "account_type": 2,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_referral_eligible": null,
            "is_fan_club_gifting_eligible": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "has_onboarded_to_text_post_app": null,
          "interop_messaging_user_fbid": "113671860027320",
          "is_active_on_text_post_app": true,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "liked_clips_count": null,
          "profile_pic_id": "3887353266858160741_787132",
          "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "third_party_downloads_enabled": 2,
          "transparency_product_enabled": false,
          "username": "natgeo"
        },
        "1ltaken_at": 1779206409,
        "media_ui_attributions_data": [],
        "linked_media_data": null,
        "linked_media_playlist_data": null,
        "is_eligible_for_shoppable_everything": null,
        "related_ads_pivots_media_info": "USER_NOT_IN_TEST_GROUP",
        "injected": null,
        "1lbrs_severity": 70,
        "ai_interactive_embodiment_attachment_style_info": null,
        "channel_tag_data": null,
        "story_prompts": null,
        "carousel_media_pending_post_count": null,
        "main_feed_carousel_starting_media_id": null,
        "1ftallest_media_aspect_ratio": null,
        "open_to_public_submission_description_text": null,
        "is_dismiss_pending_media_banner": null,
        "is_early_access_reel": false,
        "save_count": 5466,
        "enable_waist": true,
        "open_carousel_submission_state": null,
        "all_previous_submitters": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "ai_label_info": null,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMjc3NmZhZTgwNWExNDE5MThiZjQ4NTA0NWM3MzMyMDgzOTAwNTU3NjIxOTIxNzA5NTM5Iiwic2VydmVyX3Rva2VuIjoiMTc4MzAxMjE2OTI1MXwzOTAwNTU3NjIxOTIxNzA5NTM5fDE3NDcwMjk4MTc5fGU4YjRiZjdhZWYwYTBhNDRhNjlkNjNlMTE4ZjUzMzBkZDcyYTU1Njc2NWJiNTM1OTIxMzNjNzJlY2U3NGZlMmMifSwic2lnbmF0dXJlIjoiIn0=",
        "wearable_attribution_info": null,
        "accessibility_caption": null,
        "are_remixes_crosspostable": true,
        "crosspost": null,
        "crosspost_metadata": {
          "fb_crosspost_deeplink_profile_id": null,
          "fb_crosspost_fbid": null,
          "is_feedback_aggregated": null,
          "is_feed_feedback_aggregated": null,
          "th_unified_feedback_row_tap_target_url": null,
          "unified_feedback_enabled": null,
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "cta_rendering_config": {
          "multiple_cta_style": null,
          "primary_cta_type": "NONE",
          "primary_cta": {
            "cta_type": null,
            "enable_swap_for_cdd": true,
            "enable_swap_for_rap": false
          },
          "secondary_cta_type": null,
          "secondary_cta": null
        },
        "attribution_content_url": null,
        "audience": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "original_media_has_visual_reply_media": false,
        "like_and_view_counts_disabled": false,
        "share_count_disabled": false,
        "code": "DYhkH24lf3j",
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [
          {
            "__typename": "XDTUserDict",
            "strong_id__": "191074609",
            "id": "191074609",
            "full_name": "Hulu",
            "is_private": false,
            "is_verified": true,
            "profile_pic_id": "3756416250542097738_191074609",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "username": "hulu",
            "user_activation_info": {
              "activation_type": null
            }
          },
          {
            "__typename": "XDTUserDict",
            "strong_id__": "23947096",
            "id": "23947096",
            "full_name": "National Geographic Travel",
            "is_private": false,
            "is_verified": true,
            "profile_pic_id": "3887340767454691449_23947096",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "username": "natgeotravel",
            "user_activation_info": {
              "activation_type": null
            }
          },
          {
            "__typename": "XDTUserDict",
            "strong_id__": "18091046",
            "id": "18091046",
            "full_name": "National Geographic TV",
            "is_private": false,
            "is_verified": true,
            "profile_pic_id": "3887340006734059597_18091046",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "username": "natgeotv",
            "user_activation_info": {
              "activation_type": null
            }
          }
        ],
        "invited_coauthor_producers": [],
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "18115030429771953",
          "pk": "18115030429771953",
          "bit_flags": 0,
          "content_type": "comment",
          "1lcreated_at": 1779206412,
          "1lcreated_at_utc": 1779206412,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "has_translation": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "3900557621921709539",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "@antoni is on a quest to find the best sights, tastes, and experiences the world has to offer, and you're invited. \n\n#BestOfTheWorld with Antoni Porowski premieres Sunday, June 7 at 9/8c on National Geographic. Stream on @DisneyPlus and @hulu",
          "text_translation": null,
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "787132",
            "id": "787132",
            "username": "natgeo",
            "full_name": "National Geographic",
            "is_private": false,
            "1fcoeff_weight": null,
            "social_context": null,
            "is_active": null,
            "is_verified": true,
            "profile_pic_id": "3887353266858160741_787132",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "has_onboarded_to_text_post_app": null,
            "follower_count": 269145394,
            "fbid_v2": "17841400573960012"
          }
        },
        "caption_add_on": null,
        "caption_is_edited": false,
        "carousel_last_edited_at": null,
        "community_notes_info": {
          "has_viewer_submitted_note": false,
          "note_submission_disabled": false,
          "enable_submission_friction": false,
          "is_eligible_for_request_a_note": true
        },
        "can_modify_carousel": null,
        "can_viewer_save": true,
        "can_viewer_reshare": true,
        "eligible_insights_entrypoints": "NONE",
        "is_eligible_for_redesigned_insights": null,
        "has_liked": false,
        "top_likers": [],
        "facepile_top_likers": null,
        "floating_context_items": [],
        "social_context": [],
        "is_comments_gif_composer_enabled": false,
        "is_photo_comments_composer_enabled_for_author": false,
        "is_currently_promoting_by_sponsor": null,
        "is_cutout_sticker_allowed": false,
        "is_reuse_allowed": false,
        "is_post_live_clips_media": false,
        "is_quiet_post": false,
        "is_shared_from_basel": null,
        "media_attributions_data": [],
        "igbio_product": null,
        "location": null,
        "play_count": 3045697,
        "like_count": 56406,
        "client_cache_key": "MzkwMDU1NzYyMTkyMTcwOTUzOQ==.3",
        "filter_type": 0,
        "can_viewer_add_media_to_grid": null,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "subscribe_cta_visible": false,
        "video_subtitles_locale": null,
        "translated_video_subtitles": null,
        "byoa_langs": null,
        "video_sticker_locales": [],
        "sticker_translations_enabled": null,
        "original_lang_for_translations": "en",
        "is_eligible_for_autodub": false,
        "is_eligible_for_autodub_upsell": false,
        "clips_captions": null,
        "snippets_overlays": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "should_request_ads": false,
        "is_paid_partnership": false,
        "sponsor_tags": null,
        "clips_tab_pinned_user_ids": [],
        "is_in_profile_grid": false,
        "profile_grid_control_enabled": false,
        "fundraiser_tag": {
          "beneficiary_username": null,
          "beneficiary_name": null,
          "can_viewer_donate": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "has_standalone_fundraiser": false,
          "progress_str": null,
          "thumbnail_display_url": null,
          "is_media_owner_fundraiser_owner": null,
          "fundraiser_owner_username": null,
          "show_fundraiser_owner_attribution": null,
          "can_viewer_remove_fundraiser_tag": null
        },
        "comment_likes_enabled": true,
        "comments_disabled": null,
        "creative_config": null,
        "max_num_visible_preview_comments": 2,
        "has_more_comments": true,
        "has_tagged_users": true,
        "fb_user_tags": {
          "in": []
        },
        "has_reshares": null,
        "preview": null,
        "product_collection_tag": null,
        "product_suggestions": null,
        "product_tags": null,
        "photo_of_you": false,
        "is_organic_product_tagging_eligible": true,
        "media_notice": null,
        "media_overlay_info": null,
        "is_fb_only": null,
        "is_artist_pick": false,
        "can_see_insights_as_brand": false,
        "comment_count": 825,
        "comment_inform_treatment": {
          "action_type": null,
          "should_have_inform_treatment": false,
          "text": "",
          "url": null
        },
        "can_view_more_preview_comments": false,
        "hide_view_all_comment_entrypoint": true,
        "is_third_party_downloads_eligible": false,
        "ig_media_sharing_disabled": false,
        "has_viewer_saved": null,
        "number_of_qualities": 8,
        "is_dash_eligible": 1,
        "upcoming_event": null,
        "usertags": null,
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "video_versions": [
          {
            "url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "type": 101,
            "width": 720,
            "height": 1280
          }
        ],
        "1fvideo_duration": 89.3860015869,
        "1fvideo_subtitles_confidence": null,
        "video_subtitles_enabled": false,
        "video_subtitles_generated": null,
        "video_subtitles_status": null,
        "video_subtitles_uri": null,
        "visibility": null,
        "view_count": null,
        "visual_comment_reply_sticker_info": null,
        "visual_replies_info": null,
        "xpost_deny_reason": null,
        "xpost_deny_reason_enum": null,
        "threads_xpost_deny_reason": null,
        "has_audio": true,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "reshare_count": 15616,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_post_live": null,
        "deleted_reason": 0,
        "has_shared_to_fb": 0,
        "dominant_color": null,
        "music_metadata": null,
        "fb_comment_count": null,
        "fb_like_count": null,
        "fb_play_count": null,
        "ig_play_count": 3045697,
        "autodub_status": null,
        "snippets_attribution_info": null,
        "mashup_info": null,
        "enable_media_notes_production": true,
        "media_repost_count": 446,
        "media_reposter_bottomsheet_enabled": false,
        "media_ui_attributions_data_v2": [],
        "media_notes": {
          "items": []
        },
        "voice_translations_consumption_data": null,
        "clips_attribution_info": null,
        "mv_link": null,
        "mv_link_info": null,
        "shimmed_mv_link": null,
        "pk": "3900557621921709539",
        "owner": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "account_type": 2,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_referral_eligible": null,
            "is_fan_club_gifting_eligible": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "has_onboarded_to_text_post_app": null,
          "interop_messaging_user_fbid": "113671860027320",
          "is_active_on_text_post_app": true,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "liked_clips_count": null,
          "profile_pic_id": "3887353266858160741_787132",
          "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "third_party_downloads_enabled": 2,
          "transparency_product_enabled": false,
          "username": "natgeo"
        }
      },
      {
        "__typename": "XDTMediaDict",
        "strong_id__": "3932357843969243147_787132",
        "id": "3932357843969243147_787132",
        "is_fulfilled__(name:\"XDTMediaDict\")": true,
        "is_unseen_by_viewer": false,
        "carousel_media_count": null,
        "carousel_media": null,
        "content_views_count": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "width": 640
            }
          },
          "candidates": [
            {
              "estimated_scans_sizes": [
                19409,
                38819,
                58229
              ],
              "height": 1333,
              "scans_profile": "e35",
              "url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "width": 750
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 315,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_width": 1500,
              "1fthumbnail_duration": 0.1120571429,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "1fvideo_length": 11.766
            }
          }
        },
        "media_cropping_info": null,
        "media_type": 2,
        "original_height": 1920,
        "original_width": 1080,
        "profile_grid_thumbnail_fitting_style": "UNSET",
        "product_type": "clips",
        "timeline_pinned_user_ids": [],
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "account_type": 2,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_referral_eligible": null,
            "is_fan_club_gifting_eligible": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "has_onboarded_to_text_post_app": null,
          "interop_messaging_user_fbid": "113671860027320",
          "is_active_on_text_post_app": true,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "liked_clips_count": null,
          "profile_pic_id": "3887353266858160741_787132",
          "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "third_party_downloads_enabled": 2,
          "transparency_product_enabled": false,
          "username": "natgeo"
        },
        "1ltaken_at": 1782993636,
        "media_ui_attributions_data": [],
        "linked_media_data": null,
        "linked_media_playlist_data": null,
        "is_eligible_for_shoppable_everything": null,
        "related_ads_pivots_media_info": "USER_NOT_IN_TEST_GROUP",
        "injected": null,
        "1lbrs_severity": 70,
        "ai_interactive_embodiment_attachment_style_info": null,
        "channel_tag_data": null,
        "story_prompts": null,
        "carousel_media_pending_post_count": null,
        "main_feed_carousel_starting_media_id": null,
        "1ftallest_media_aspect_ratio": null,
        "open_to_public_submission_description_text": null,
        "is_dismiss_pending_media_banner": null,
        "is_early_access_reel": false,
        "save_count": 1271,
        "enable_waist": true,
        "open_carousel_submission_state": null,
        "all_previous_submitters": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "ai_label_info": null,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMjc3NmZhZTgwNWExNDE5MThiZjQ4NTA0NWM3MzMyMDgzOTMyMzU3ODQzOTY5MjQzMTQ3Iiwic2VydmVyX3Rva2VuIjoiMTc4MzAxMjE2OTI2MHwzOTMyMzU3ODQzOTY5MjQzMTQ3fDE3NDcwMjk4MTc5fGE0OWE3ZTViYzE3MzIyZGUyODBkNTUxYTMyNWQ3ZmMzZTRmOGNkYzg3ZWNmMTI2MWQzYWJlNjE0NDIyOWExNzgifSwic2lnbmF0dXJlIjoiIn0=",
        "wearable_attribution_info": null,
        "accessibility_caption": null,
        "are_remixes_crosspostable": true,
        "crosspost": null,
        "crosspost_metadata": {
          "fb_crosspost_deeplink_profile_id": null,
          "fb_crosspost_fbid": null,
          "is_feedback_aggregated": null,
          "is_feed_feedback_aggregated": null,
          "th_unified_feedback_row_tap_target_url": null,
          "unified_feedback_enabled": null,
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "cta_rendering_config": {
          "multiple_cta_style": null,
          "primary_cta_type": "NONE",
          "primary_cta": {
            "cta_type": null,
            "enable_swap_for_cdd": true,
            "enable_swap_for_rap": false
          },
          "secondary_cta_type": null,
          "secondary_cta": null
        },
        "attribution_content_url": null,
        "audience": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "original_media_has_visual_reply_media": false,
        "like_and_view_counts_disabled": false,
        "share_count_disabled": false,
        "code": "DaSip_jgfgL",
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [
          {
            "__typename": "XDTUserDict",
            "strong_id__": "23947096",
            "id": "23947096",
            "full_name": "National Geographic Travel",
            "is_private": false,
            "is_verified": true,
            "profile_pic_id": "3887340767454691449_23947096",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "username": "natgeotravel",
            "user_activation_info": {
              "activation_type": null
            }
          }
        ],
        "invited_coauthor_producers": [],
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "18134275528592277",
          "pk": "18134275528592277",
          "bit_flags": 0,
          "content_type": "comment",
          "1lcreated_at": 1783010885,
          "1lcreated_at_utc": 1783010885,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "has_translation": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "3932357843969243147",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "A moment of awe. While searching for the Seven Natural Wonders of America, @debrobertsabc and National Geographic Explorer James Edward Mills (@thejoytripproject) captured this beautiful view. Can you guess where they are? \n\nDiscover more beauty and nature in the final Wonders of America list, revealed during the 24-hour “Disney Celebrates America” live event special on July 4th on ABC, Disney+ and Nat Geo.",
          "text_translation": "A moment of awe. While searching for the Seven Natural Wonders of America, @debrobertsabc and National Geographic Explorer James Edward Mills (@thejoytripproject) captured this beautiful view. Can you guess where they are? \n\n Discover more beauty and nature in the final Wonders of America list, revealed during the 24-hour “Disney Celebrates America” live event special on July 4th on ABC, Disney+ and Nat Geo.",
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "787132",
            "id": "787132",
            "username": "natgeo",
            "full_name": "National Geographic",
            "is_private": false,
            "1fcoeff_weight": null,
            "social_context": null,
            "is_active": null,
            "is_verified": true,
            "profile_pic_id": "3887353266858160741_787132",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "has_onboarded_to_text_post_app": null,
            "follower_count": 269145394,
            "fbid_v2": "17841400573960012"
          }
        },
        "caption_add_on": null,
        "caption_is_edited": true,
        "carousel_last_edited_at": null,
        "community_notes_info": {
          "has_viewer_submitted_note": false,
          "note_submission_disabled": false,
          "enable_submission_friction": false,
          "is_eligible_for_request_a_note": true
        },
        "can_modify_carousel": null,
        "can_viewer_save": true,
        "can_viewer_reshare": true,
        "eligible_insights_entrypoints": "NONE",
        "is_eligible_for_redesigned_insights": null,
        "has_liked": false,
        "top_likers": [],
        "facepile_top_likers": null,
        "floating_context_items": [],
        "social_context": [],
        "is_comments_gif_composer_enabled": false,
        "is_photo_comments_composer_enabled_for_author": false,
        "is_currently_promoting_by_sponsor": null,
        "is_cutout_sticker_allowed": false,
        "is_reuse_allowed": false,
        "is_post_live_clips_media": false,
        "is_quiet_post": false,
        "is_shared_from_basel": null,
        "media_attributions_data": [],
        "igbio_product": null,
        "location": null,
        "play_count": 1236645,
        "like_count": 46596,
        "client_cache_key": "MzkzMjM1Nzg0Mzk2OTI0MzE0Nw==.3",
        "filter_type": 0,
        "can_viewer_add_media_to_grid": null,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "subscribe_cta_visible": false,
        "video_subtitles_locale": null,
        "translated_video_subtitles": null,
        "byoa_langs": null,
        "video_sticker_locales": [],
        "sticker_translations_enabled": null,
        "original_lang_for_translations": null,
        "is_eligible_for_autodub": false,
        "is_eligible_for_autodub_upsell": false,
        "clips_captions": null,
        "snippets_overlays": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "should_request_ads": false,
        "is_paid_partnership": false,
        "sponsor_tags": null,
        "clips_tab_pinned_user_ids": [],
        "is_in_profile_grid": false,
        "profile_grid_control_enabled": false,
        "fundraiser_tag": {
          "beneficiary_username": null,
          "beneficiary_name": null,
          "can_viewer_donate": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "has_standalone_fundraiser": false,
          "progress_str": null,
          "thumbnail_display_url": null,
          "is_media_owner_fundraiser_owner": null,
          "fundraiser_owner_username": null,
          "show_fundraiser_owner_attribution": null,
          "can_viewer_remove_fundraiser_tag": null
        },
        "comment_likes_enabled": true,
        "comments_disabled": null,
        "creative_config": null,
        "max_num_visible_preview_comments": 2,
        "has_more_comments": true,
        "has_tagged_users": true,
        "fb_user_tags": {
          "in": []
        },
        "has_reshares": null,
        "preview": null,
        "product_collection_tag": null,
        "product_suggestions": null,
        "product_tags": null,
        "photo_of_you": false,
        "is_organic_product_tagging_eligible": true,
        "media_notice": null,
        "media_overlay_info": null,
        "is_fb_only": null,
        "is_artist_pick": false,
        "can_see_insights_as_brand": false,
        "comment_count": 406,
        "comment_inform_treatment": {
          "action_type": null,
          "should_have_inform_treatment": false,
          "text": "",
          "url": null
        },
        "can_view_more_preview_comments": false,
        "hide_view_all_comment_entrypoint": true,
        "is_third_party_downloads_eligible": false,
        "ig_media_sharing_disabled": false,
        "has_viewer_saved": null,
        "number_of_qualities": 8,
        "is_dash_eligible": 1,
        "upcoming_event": null,
        "usertags": null,
        "video_codec": "av01.0.05M.08",
        "video_versions": [
          {
            "url": "https://scontent-dfw5-2.cdninstagram.com/...",
            "type": 101,
            "width": 720,
            "height": 1280
          }
        ],
        "1fvideo_duration": 11.765999794,
        "1fvideo_subtitles_confidence": null,
        "video_subtitles_enabled": false,
        "video_subtitles_generated": null,
        "video_subtitles_status": null,
        "video_subtitles_uri": null,
        "visibility": null,
        "view_count": null,
        "visual_comment_reply_sticker_info": null,
        "visual_replies_info": null,
        "xpost_deny_reason": null,
        "xpost_deny_reason_enum": null,
        "threads_xpost_deny_reason": null,
        "has_audio": true,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "reshare_count": 1378,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_post_live": null,
        "deleted_reason": 0,
        "has_shared_to_fb": 0,
        "dominant_color": null,
        "music_metadata": null,
        "fb_comment_count": null,
        "fb_like_count": null,
        "fb_play_count": null,
        "ig_play_count": 1236645,
        "autodub_status": null,
        "snippets_attribution_info": null,
        "mashup_info": null,
        "enable_media_notes_production": true,
        "media_repost_count": 510,
        "media_reposter_bottomsheet_enabled": false,
        "media_ui_attributions_data_v2": [],
        "media_notes": {
          "items": []
        },
        "voice_translations_consumption_data": null,
        "clips_attribution_info": null,
        "mv_link": null,
        "mv_link_info": null,
        "shimmed_mv_link": null,
        "pk": "3932357843969243147",
        "owner": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "account_type": 2,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_referral_eligible": null,
            "is_fan_club_gifting_eligible": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "has_onboarded_to_text_post_app": null,
          "interop_messaging_user_fbid": "113671860027320",
          "is_active_on_text_post_app": true,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "liked_clips_count": null,
          "profile_pic_id": "3887353266858160741_787132",
          "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "third_party_downloads_enabled": 2,
          "transparency_product_enabled": false,
          "username": "natgeo"
        }
      }
    ]
  },
  "next_page_id": "QVFCbGVKc0Nkc2NkVE5rUHZhbXZVWHluMnUxTGdmTkRaWS1Jb3N0bDZTbDdxbGRma0FIVkxtQWdYUDhJNTZMZ0EzXzE3LXhnR1VMTV9oU2MzQWNoekdTZw=="
}
```

</details>

---

### GET /g2/user/posts

Web posts use a username and a raw envelope distinct from /g2/user/medias.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/posts?username=natgeo"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/posts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"username": "natgeo"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/posts?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "data": {
      "xdt_api__v1__feed__user_timeline_graphql_connection": {
        "edges": [
          {
            "node": {
              "code": "Dfa5-jix5gw",
              "pk": "4024784204432119856",
              "id": "4024784204432119856_787132",
              "boosted_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "caption": {
                "has_translation": null,
                "created_at": 1794063603,
                "pk": "18121891846987462",
                "text": "From harsh conditions to rival predators, these wolves face danger at every turn. But one of their greatest struggles may also be the simplest: finding enough food to survive.\n\n#WolvesUpClose with @bertiegregory is now streaming on @DisneyPlus and @hulu."
              },
              "caption_is_edited": false,
              "feed_demotion_control": null,
              "feed_recs_demotion_control": null,
              "taken_at": 1794063602,
              "inventory_source": null,
              "video_versions": [
                {
                  "width": 720,
                  "height": 1280,
                  "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                  "type": 101
                }
              ],
              "is_dash_eligible": 1,
              "number_of_qualities": 8,
              "image_versions2": {
                "candidates": [
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 1920,
                    "width": 1080
                  },
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 1280,
                    "width": 720
                  },
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 1138,
                    "width": 640
                  }
                ]
              },
              "sharing_friction_info": {
                "bloks_app_url": null,
                "should_have_sharing_friction": false
              },
              "is_paid_partnership": false,
              "sponsor_tags": null,
              "original_height": 1920,
              "original_width": 1080,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQUhldFF1TUh6SHVpZ3FrMWlDMVdKNlI0MDI0Nzg0MjA0NDMyMTE5ODU2Iiwic2VydmVyX3Rva2VuIjoiMTc5NDU3NzYyOTA4Nnw0MDI0Nzg0MjA0NDMyMTE5ODU2fDU1NTIzOTMwNjY1fGM4NDUwZjI4ZWVlMGJhZjJhMTQyZTNhNzdjNjVmMDUxODc0MzJiZTM5N2Y1ZTQxNDI3OWE1YmU1ZmRkNTRhMGQifSwic2lnbmF0dXJlIjoiIn0=",
              "link": null,
              "story_cta": null,
              "user": {
                "pk": "787132",
                "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                "username": "natgeo",
                "is_private": false,
                "is_embeds_disabled": false,
                "is_unpublished": false,
                "is_verified": true,
                "latest_besties_reel_media": null,
                "latest_reel_media": 1794520808,
                "live_broadcast_visibility": null,
                "live_broadcast_id": null,
                "show_account_transparency_details": true,
                "transparency_product": null,
                "transparency_product_enabled": false,
                "transparency_label": null,
                "ai_agent_owner_username": null,
                "id": "787132",
                "aigm_account_label_info": {
                  "attribution_label_text": null,
                  "is_auto_detected": false,
                  "is_enabled": false,
                  "is_manually_enabled": false
                },
                "is_ai_user": null,
                "hd_profile_pic_url_info": {
                  "url": "https://scontent-dfw6-2.cdninstagram.com/..."
                },
                "__typename": "XDTUserDict",
                "full_name": "National Geographic"
              },
              "group": null,
              "coauthor_producers": [
                {
                  "pk": "7522677467",
                  "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                  "is_unpublished": false,
                  "username": "disneyplus",
                  "is_verified": true,
                  "id": "7522677467",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  },
                  "__typename": "XDTUserDict",
                  "full_name": "Disney+",
                  "supervision_info": null
                },
                {
                  "pk": "1029649300",
                  "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                  "is_unpublished": false,
                  "username": "natgeoanimals",
                  "is_verified": true,
                  "id": "1029649300",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  },
                  "__typename": "XDTUserDict",
                  "full_name": "National Geographic Animals",
                  "supervision_info": null
                },
                {
                  "pk": "18091046",
                  "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                  "is_unpublished": false,
                  "username": "natgeotv",
                  "is_verified": true,
                  "id": "18091046",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  },
                  "__typename": "XDTUserDict",
                  "full_name": "National Geographic TV",
                  "supervision_info": null
                }
              ],
              "invited_coauthor_producers": [],
              "follow_hashtag_info": null,
              "title": null,
              "comment_count": 497,
              "comments_disabled": null,
              "commenting_disabled_for_viewer": null,
              "like_and_view_counts_disabled": false,
              "has_liked": false,
              "top_likers": [],
              "facepile_top_likers": [],
              "like_count": 128376,
              "preview": null,
              "can_see_insights_as_brand": false,
              "social_context": [],
              "view_count": null,
              "can_reshare": null,
              "can_viewer_reshare": true,
              "ig_media_sharing_disabled": false,
              "photo_of_you": false,
              "product_type": "clips",
              "media_type": 2,
              "usertags": {
                "in": [
                  {
                    "user": {
                      "pk": "18091046",
                      "full_name": "National Geographic TV",
                      "username": "natgeotv",
                      "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                      "is_verified": true,
                      "id": "18091046",
                      "aigm_account_label_info": {
                        "attribution_label_text": null,
                        "is_auto_detected": false,
                        "is_enabled": false,
                        "is_manually_enabled": false
                      }
                    },
                    "position": [
                      0,
                      0
                    ]
                  },
                  {
                    "user": {
                      "pk": "191074609",
                      "full_name": "Hulu",
                      "username": "hulu",
                      "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                      "is_verified": true,
                      "id": "191074609",
                      "aigm_account_label_info": {
                        "attribution_label_text": null,
                        "is_auto_detected": false,
                        "is_enabled": false,
                        "is_manually_enabled": false
                      }
                    },
                    "position": [
                      0,
                      0
                    ]
                  },
                  {
                    "user": {
                      "pk": "1029649300",
                      "full_name": "National Geographic Animals",
                      "username": "natgeoanimals",
                      "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                      "is_verified": true,
                      "id": "1029649300",
                      "aigm_account_label_info": {
                        "attribution_label_text": null,
                        "is_auto_detected": false,
                        "is_enabled": false,
                        "is_manually_enabled": false
                      }
                    },
                    "position": [
                      0,
                      0
                    ]
                  }
                ]
              },
              "media_overlay_info": null,
              "carousel_parent_id": null,
              "carousel_media_count": null,
              "carousel_media": null,
              "location": null,
              "has_audio": true,
              "is_shared_from_basel": null,
              "clips_attribution_info": null,
              "media_attributions_data": [],
              "wearable_attribution_info": null,
              "ai_label_info": null,
              "accessibility_caption": null,
              "audience": null,
              "display_uri": null,
              "media_cropping_info": {
                "square_crop": null,
                "four_by_three_crop": {
                  "crop_bottom": 0.80090497737557,
                  "crop_left": 0,
                  "crop_right": 1,
                  "crop_top": 0.052036199095022
                }
              },
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "thumbnails": null,
              "timeline_pinned_user_ids": [
                "1029649300",
                "787132"
              ],
              "upcoming_event": null,
              "media_notes": {
                "items": []
              },
              "ai_interactive_embodiment_attachment_style_info": null,
              "longform_clip_metadata": null,
              "longform_title": null,
              "associated_clip_medias": null,
              "is_fb_only": null,
              "is_internal_only": null,
              "logging_info_token": null,
              "explore": null,
              "main_feed_carousel_starting_media_id": null,
              "is_seen": null,
              "floating_context_items": [],
              "tappable_elements": [],
              "all_previous_submitters": null,
              "is_in_profile_grid": false,
              "profile_grid_control_enabled": false,
              "headline": null,
              "hidden_likes_string_variant": -1,
              "fb_like_count": null,
              "crosspost_metadata": {
                "is_feedback_aggregated": null,
                "is_feed_feedback_aggregated": null
              },
              "enable_media_notes_production": true,
              "media_repost_count": 2575,
              "saved_collection_ids": null,
              "has_viewer_saved": null,
              "owner_id": {
                "pk": "787132",
                "id": "787132"
              },
              "fb_comment_count": null,
              "creative_config": null,
              "link_text": null,
              "__typename": "XDTMediaDict"
            },
            "cursor": null
          },
          {
            "node": {
              "code": "DfAWxdIFmVB",
              "pk": "4017311023166285121",
              "id": "4017311023166285121_787132",
              "boosted_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "caption": {
                "has_translation": null,
                "created_at": 1793124005,
                "pk": "18058271930575178",
                "text": "Even a moment’s rest on Everest can come with a reminder of just how unpredictable the mountain can be.\n\nFrom Oscar®-winning filmmakers @chaivasarhelyi and @jimmychin, EVEREST: THE OTHER SIDE, only in theaters and IMAX worldwide on October 30."
              },
              "caption_is_edited": false,
              "feed_demotion_control": null,
              "feed_recs_demotion_control": null,
              "taken_at": 1793124003,
              "inventory_source": null,
              "video_versions": [
                {
                  "width": 720,
                  "height": 1280,
                  "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                  "type": 101
                }
              ],
              "is_dash_eligible": 1,
              "number_of_qualities": 8,
              "image_versions2": {
                "candidates": [
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 1920,
                    "width": 1080
                  },
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 1280,
                    "width": 720
                  },
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 1138,
                    "width": 640
                  }
                ]
              },
              "sharing_friction_info": {
                "bloks_app_url": null,
                "should_have_sharing_friction": false
              },
              "is_paid_partnership": false,
              "sponsor_tags": null,
              "original_height": 1920,
              "original_width": 1080,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQUhldFF1TUh6SHVpZ3FrMWlDMVdKNlI0MDE3MzExMDIzMTY2Mjg1MTIxIiwic2VydmVyX3Rva2VuIjoiMTc5NDU3NzYyOTA5M3w0MDE3MzExMDIzMTY2Mjg1MTIxfDU1NTIzOTMwNjY1fGEwZThjZDVkNzhjYTZmYWM2ODc4YzZiMzY2MTY2YWQyZmFmYmM1N2U0ZTcyNDhlZGI4NGIyZDc4NDFhYmVjMmEifSwic2lnbmF0dXJlIjoiIn0=",
              "link": null,
              "story_cta": null,
              "user": {
                "pk": "787132",
                "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                "username": "natgeo",
                "is_private": false,
                "is_embeds_disabled": false,
                "is_unpublished": false,
                "is_verified": true,
                "latest_besties_reel_media": null,
                "latest_reel_media": 1794520808,
                "live_broadcast_visibility": null,
                "live_broadcast_id": null,
                "show_account_transparency_details": true,
                "transparency_product": null,
                "transparency_product_enabled": false,
                "transparency_label": null,
                "ai_agent_owner_username": null,
                "id": "787132",
                "aigm_account_label_info": {
                  "attribution_label_text": null,
                  "is_auto_detected": false,
                  "is_enabled": false,
                  "is_manually_enabled": false
                },
                "is_ai_user": null,
                "hd_profile_pic_url_info": {
                  "url": "https://scontent-dfw6-2.cdninstagram.com/..."
                },
                "__typename": "XDTUserDict",
                "full_name": "National Geographic"
              },
              "group": null,
              "coauthor_producers": [
                {
                  "pk": "215468332",
                  "profile_pic_url": "https://scontent-dfw5-1.cdninstagram.com/...",
                  "is_unpublished": false,
                  "username": "chaivasarhelyi",
                  "is_verified": true,
                  "id": "215468332",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  },
                  "__typename": "XDTUserDict",
                  "full_name": "Chai Vasarhelyi",
                  "supervision_info": null
                },
                {
                  "pk": "640626522",
                  "profile_pic_url": "https://scontent-dfw5-3.cdninstagram.com/...",
                  "is_unpublished": false,
                  "username": "jimwmorrison",
                  "is_verified": true,
                  "id": "640626522",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  },
                  "__typename": "XDTUserDict",
                  "full_name": "Jim Morrison",
                  "supervision_info": null
                },
                {
                  "pk": "4721025",
                  "profile_pic_url": "https://scontent-dfw6-1.cdninstagram.com/...",
                  "is_unpublished": false,
                  "username": "jimmychin",
                  "is_verified": true,
                  "id": "4721025",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  },
                  "__typename": "XDTUserDict",
                  "full_name": "Jimmy Chin",
                  "supervision_info": null
                }
              ],
              "invited_coauthor_producers": [],
              "follow_hashtag_info": null,
              "title": null,
              "comment_count": 273,
              "comments_disabled": null,
              "commenting_disabled_for_viewer": null,
              "like_and_view_counts_disabled": false,
              "has_liked": false,
              "top_likers": [],
              "facepile_top_likers": [],
              "like_count": 46352,
              "preview": null,
              "can_see_insights_as_brand": false,
              "social_context": [],
              "view_count": null,
              "can_reshare": null,
              "can_viewer_reshare": true,
              "ig_media_sharing_disabled": false,
              "photo_of_you": false,
              "product_type": "clips",
              "media_type": 2,
              "usertags": {
                "in": [
                  {
                    "user": {
                      "pk": "4721025",
                      "full_name": "Jimmy Chin",
                      "username": "jimmychin",
                      "profile_pic_url": "https://scontent-dfw6-1.cdninstagram.com/...",
                      "is_verified": true,
                      "id": "4721025",
                      "aigm_account_label_info": {
                        "attribution_label_text": null,
                        "is_auto_detected": false,
                        "is_enabled": false,
                        "is_manually_enabled": false
                      }
                    },
                    "position": [
                      0,
                      0
                    ]
                  },
                  {
                    "user": {
                      "pk": "215468332",
                      "full_name": "Chai Vasarhelyi",
                      "username": "chaivasarhelyi",
                      "profile_pic_url": "https://scontent-dfw5-1.cdninstagram.com/...",
                      "is_verified": true,
                      "id": "215468332",
                      "aigm_account_label_info": {
                        "attribution_label_text": null,
                        "is_auto_detected": false,
                        "is_enabled": false,
                        "is_manually_enabled": false
                      }
                    },
                    "position": [
                      0,
                      0
                    ]
                  },
                  {
                    "user": {
                      "pk": "388180923",
                      "full_name": "Walt Disney Studios",
                      "username": "disneystudios",
                      "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                      "is_verified": true,
                      "id": "388180923",
                      "aigm_account_label_info": {
                        "attribution_label_text": null,
                        "is_auto_detected": false,
                        "is_enabled": false,
                        "is_manually_enabled": false
                      }
                    },
                    "position": [
                      0,
                      0
                    ]
                  }
                ]
              },
              "media_overlay_info": null,
              "carousel_parent_id": null,
              "carousel_media_count": null,
              "carousel_media": null,
              "location": null,
              "has_audio": true,
              "is_shared_from_basel": null,
              "clips_attribution_info": null,
              "media_attributions_data": [],
              "wearable_attribution_info": null,
              "ai_label_info": null,
              "accessibility_caption": null,
              "audience": null,
              "display_uri": null,
              "media_cropping_info": null,
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "thumbnails": null,
              "timeline_pinned_user_ids": [
                "787132"
              ],
              "upcoming_event": null,
              "media_notes": {
                "items": []
              },
              "ai_interactive_embodiment_attachment_style_info": null,
              "longform_clip_metadata": null,
              "longform_title": null,
              "associated_clip_medias": null,
              "is_fb_only": null,
              "is_internal_only": null,
              "logging_info_token": null,
              "explore": null,
              "main_feed_carousel_starting_media_id": null,
              "is_seen": null,
              "floating_context_items": [],
              "tappable_elements": [],
              "all_previous_submitters": null,
              "is_in_profile_grid": false,
              "profile_grid_control_enabled": false,
              "headline": null,
              "hidden_likes_string_variant": -1,
              "fb_like_count": null,
              "crosspost_metadata": {
                "is_feedback_aggregated": null,
                "is_feed_feedback_aggregated": null
              },
              "enable_media_notes_production": true,
              "media_repost_count": 344,
              "saved_collection_ids": null,
              "has_viewer_saved": null,
              "owner_id": {
                "pk": "787132",
                "id": "787132"
              },
              "fb_comment_count": null,
              "creative_config": null,
              "link_text": null,
              "__typename": "XDTMediaDict"
            },
            "cursor": null
          },
          {
            "node": {
              "code": "DeuOR-CjKE9",
              "pk": "4012207125530714429",
              "id": "4012207125530714429_787132",
              "boosted_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "caption": {
                "has_translation": null,
                "created_at": 1792512391,
                "pk": "17944239555087773",
                "text": "Some of the best reasons to travel in 2027 are far from the usual destinations. 🌎\n\nNational Geographic’s picks for Best of the World 2027 are here and features 25 destinations across six continents. \n\nWhether you're drawn to places steeped in history or the thrill of exploring the wild, there's no shortage of experiences worth planning a trip around. \n\nFind your next adventure and see our full #BestOfTheWorld 2027 guide at the link in bio. \n\nPhotograph by Thomas Ekström"
              },
              "caption_is_edited": false,
              "feed_demotion_control": null,
              "feed_recs_demotion_control": null,
              "taken_at": 1792512390,
              "inventory_source": null,
              "video_versions": null,
              "is_dash_eligible": null,
              "number_of_qualities": null,
              "image_versions2": {
                "candidates": [
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 1350,
                    "width": 1080
                  },
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 900,
                    "width": 720
                  },
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 800,
                    "width": 640
                  }
                ]
              },
              "sharing_friction_info": {
                "bloks_app_url": null,
                "should_have_sharing_friction": false
              },
              "is_paid_partnership": false,
              "sponsor_tags": null,
              "original_height": 1350,
              "original_width": 1080,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQUhldFF1TUh6SHVpZ3FrMWlDMVdKNlI0MDEyMjA3MTI1NTMwNzE0NDI5Iiwic2VydmVyX3Rva2VuIjoiMTc5NDU3NzYyOTA5Nnw0MDEyMjA3MTI1NTMwNzE0NDI5fDU1NTIzOTMwNjY1fDc0MzYxOGNmZTlhYjg1NTM1NTE1Y2Q2ZGRmYWUxZjdmN2RjMjlmYzVhMjI1MzllZGI1ODE1ZmIyMmEwMDVjY2YifSwic2lnbmF0dXJlIjoiIn0=",
              "link": null,
              "story_cta": null,
              "user": {
                "pk": "787132",
                "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                "username": "natgeo",
                "is_private": false,
                "is_embeds_disabled": false,
                "is_unpublished": false,
                "is_verified": true,
                "latest_besties_reel_media": null,
                "latest_reel_media": 1794520808,
                "live_broadcast_visibility": null,
                "live_broadcast_id": null,
                "show_account_transparency_details": true,
                "transparency_product": null,
                "transparency_product_enabled": false,
                "transparency_label": null,
                "ai_agent_owner_username": null,
                "id": "787132",
                "aigm_account_label_info": {
                  "attribution_label_text": null,
                  "is_auto_detected": false,
                  "is_enabled": false,
                  "is_manually_enabled": false
                },
                "is_ai_user": null,
                "hd_profile_pic_url_info": {
                  "url": "https://scontent-dfw6-2.cdninstagram.com/..."
                },
                "__typename": "XDTUserDict",
                "full_name": "National Geographic"
              },
              "group": null,
              "coauthor_producers": [
                {
                  "pk": "23947096",
                  "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                  "is_unpublished": false,
                  "username": "natgeotravel",
                  "is_verified": true,
                  "id": "23947096",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  },
                  "__typename": "XDTUserDict",
                  "full_name": "National Geographic Travel",
                  "supervision_info": null
                }
              ],
              "invited_coauthor_producers": [],
              "follow_hashtag_info": null,
              "title": null,
              "comment_count": 283,
              "comments_disabled": null,
              "commenting_disabled_for_viewer": null,
              "like_and_view_counts_disabled": false,
              "has_liked": false,
              "top_likers": [],
              "facepile_top_likers": [],
              "like_count": 16771,
              "preview": null,
              "can_see_insights_as_brand": false,
              "social_context": [],
              "view_count": null,
              "can_reshare": null,
              "can_viewer_reshare": true,
              "ig_media_sharing_disabled": false,
              "photo_of_you": false,
              "product_type": "feed",
              "media_type": 1,
              "usertags": {
                "in": [
                  {
                    "user": {
                      "pk": "23947096",
                      "full_name": "National Geographic Travel",
                      "username": "natgeotravel",
                      "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                      "is_verified": true,
                      "id": "23947096",
                      "aigm_account_label_info": {
                        "attribution_label_text": null,
                        "is_auto_detected": false,
                        "is_enabled": false,
                        "is_manually_enabled": false
                      }
                    },
                    "position": [
                      0.5,
                      0.5
                    ]
                  }
                ]
              },
              "media_overlay_info": null,
              "carousel_parent_id": null,
              "carousel_media_count": null,
              "carousel_media": null,
              "location": null,
              "has_audio": null,
              "is_shared_from_basel": null,
              "clips_attribution_info": null,
              "media_attributions_data": [],
              "wearable_attribution_info": null,
              "ai_label_info": null,
              "accessibility_caption": null,
              "audience": null,
              "display_uri": null,
              "media_cropping_info": null,
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "thumbnails": null,
              "timeline_pinned_user_ids": [
                "787132",
                "23947096"
              ],
              "upcoming_event": null,
              "media_notes": {
                "items": []
              },
              "ai_interactive_embodiment_attachment_style_info": null,
              "longform_clip_metadata": null,
              "longform_title": null,
              "associated_clip_medias": null,
              "is_fb_only": null,
              "is_internal_only": null,
              "logging_info_token": null,
              "explore": null,
              "main_feed_carousel_starting_media_id": null,
              "is_seen": null,
              "floating_context_items": [],
              "tappable_elements": [],
              "all_previous_submitters": null,
              "is_in_profile_grid": false,
              "profile_grid_control_enabled": false,
              "headline": null,
              "hidden_likes_string_variant": -1,
              "fb_like_count": null,
              "crosspost_metadata": {
                "is_feedback_aggregated": null,
                "is_feed_feedback_aggregated": null
              },
              "enable_media_notes_production": true,
              "media_repost_count": 177,
              "saved_collection_ids": null,
              "has_viewer_saved": null,
              "owner_id": {
                "pk": "787132",
                "id": "787132"
              },
              "fb_comment_count": null,
              "creative_config": null,
              "link_text": null,
              "__typename": "XDTMediaDict"
            },
            "cursor": null
          }
        ],
        "page_info": {
          "end_cursor": "AQHTyITYnQye3l3XuiCp_k5r5B0mzeVhLg_DR5T5fd7uS3m0zBEfZ-twq1oqnIpGHerhO0ChXFotgiu9dTA0xe3z5Q",
          "has_next_page": true,
          "has_previous_page": false,
          "start_cursor": null
        }
      }
    },
    "extensions": {
      "all_video_dash_prefetch_representations": [
        {
          "initial_representation_ids": [],
          "representations": [
            {
              "representation_id": "1137359185700314v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "bandwidth": 190731,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:49.2,480:42.8,720:37.8,1080:36.1",
              "playback_resolution_csvqm": "0:100,360:87.1,480:82.1,720:72.6,1080:61.7",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 957
                },
                {
                  "start": 958,
                  "end": 162421
                }
              ]
            },
            {
              "representation_id": "1137359172366982v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw5-2.cdninstagram.com/...",
              "bandwidth": 260268,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:56.6,480:50.3,720:44.2,1080:42",
              "playback_resolution_csvqm": "0:100,360:90.6,480:86.3,720:78.4,1080:68.4",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 957
                },
                {
                  "start": 958,
                  "end": 218712
                }
              ]
            },
            {
              "representation_id": "1137359189033647v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw6-1.cdninstagram.com/...",
              "bandwidth": 352092,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:64,480:57.5,720:51.5,1080:48.3",
              "playback_resolution_csvqm": "0:100,360:94.1,480:90.9,720:84.3,1080:75.2",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 957
                },
                {
                  "start": 958,
                  "end": 289289
                }
              ]
            }
          ],
          "video_id": "4024784204432119856"
        },
        {
          "initial_representation_ids": [],
          "representations": [
            {
              "representation_id": "2729697954099326v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.30.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw5-1.cdninstagram.com/...",
              "bandwidth": 122315,
              "height": 960,
              "width": 540,
              "playback_resolution_mos": "0:100,360:60.6,480:57.4,720:54.9,1080:55.1",
              "playback_resolution_csvqm": "0:100,360:89.3,480:85,720:77.1,1080:69.7",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 1017
                },
                {
                  "start": 1018,
                  "end": 123229
                }
              ]
            },
            {
              "representation_id": "2729697960765992v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw5-1.cdninstagram.com/...",
              "bandwidth": 166528,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:66.9,480:63.9,720:60.8,1080:60.5",
              "playback_resolution_csvqm": "0:100,360:92.3,480:89,720:82.5,1080:76.3",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 1017
                },
                {
                  "start": 1018,
                  "end": 171126
                }
              ]
            },
            {
              "representation_id": "2729697964099325v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw5-3.cdninstagram.com/...",
              "bandwidth": 235843,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:75.4,480:72.8,720:69.8,1080:68.7",
              "playback_resolution_csvqm": "0:100,360:95.5,480:93.4,720:88.2,1080:82.9",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 1017
                },
                {
                  "start": 1018,
                  "end": 253706
                }
              ]
            }
          ],
          "video_id": "4017311023166285121"
        },
        {
          "initial_representation_ids": [],
          "representations": [
            {
              "representation_id": "1423131986306482v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw6-1.cdninstagram.com/...",
              "bandwidth": 137889,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:43.1,480:40.7,720:41.2,1080:44.1",
              "playback_resolution_csvqm": "0:100,360:89.3,480:85.9,720:78.6,1080:68.2",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 897
                },
                {
                  "start": 898,
                  "end": 89261
                }
              ]
            },
            {
              "representation_id": "1423131969639817v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw5-3.cdninstagram.com/...",
              "bandwidth": 233574,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:56.8,480:52.5,720:50.9,1080:52.1",
              "playback_resolution_csvqm": "0:100,360:94.3,480:92.7,720:88.1,1080:79.5",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 897
                },
                {
                  "start": 898,
                  "end": 156925
                }
              ]
            },
            {
              "representation_id": "1423131996306481v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw5-1.cdninstagram.com/...",
              "bandwidth": 331153,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:65.6,480:60.5,720:57.7,1080:57.7",
              "playback_resolution_csvqm": "0:100,360:96,480:94.9,720:91.6,1080:84.6",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                },
                {
                  "start": 818,
                  "end": 897
                },
                {
                  "start": 898,
                  "end": 224401
                }
              ]
            }
          ],
          "video_id": "4029055711035134099"
        }
      ],
      "server_metadata": {
        "request_start_time_ms": 1794577628814,
        "time_at_flush_ms": 1794577629195
      },
      "is_final": true
    }
  },
  "next_page_id": "AQHTyITYnQye3l3XuiCp_k5r5B0mzeVhLg_DR5T5fd7uS3m0zBEfZ-twq1oqnIpGHerhO0ChXFotgiu9dTA0xe3z5Q"
}
```

</details>

---

### GET /g2/user/reposts

Web alternative to /gql/user/reposts with its own raw envelope and cursor.

Pass next_page_id as page_id. Serving-viewer data is omitted.
Media items are reduced web profile cards (about 30-40 fields instead of
~180 in the mobile route); video_versions and other video data may be
missing. Not a drop-in replacement: JSON layout and cursor differ.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/reposts?user_id=787132"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/reposts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/reposts?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "data": {
      "fetch__XDTUserDict": {
        "user_reposts_timeline": {
          "repost_grid_items": [
            {
              "media": {
                "pk": "4009112900086468565",
                "accessibility_caption": null,
                "caption": {
                  "pk": "18095354498675462",
                  "text": "Pigeons weren't always considered pests. For thousands of years, humans prized them as pets, trusted them to deliver important messages, and even celebrated them as war heroes. So how did one of humanity's oldest animal companions end up with the nickname “rats with wings”?\n\nHead to the link in bio to learn more.\n\nPhotograph by Carlos Carreno, Getty Images"
                },
                "audience": null,
                "carousel_media_count": null,
                "display_uri": null,
                "media_type": 1,
                "carousel_media": null,
                "image_versions2": {
                  "candidates": [
                    {
                      "height": 1350,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 1080
                    },
                    {
                      "height": 900,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 720
                    },
                    {
                      "height": 800,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 640
                    }
                  ]
                },
                "code": "DejOvECFw_V",
                "media_cropping_info": null,
                "profile_grid_thumbnail_fitting_style": "UNSET",
                "media_overlay_info": null,
                "preview": null,
                "product_type": "feed",
                "thumbnails": null,
                "timeline_pinned_user_ids": [],
                "upcoming_event": null,
                "user": {
                  "pk": "379895100",
                  "username": "natgeohistory",
                  "id": "379895100",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  }
                },
                "media_notes": {
                  "items": []
                },
                "like_count": 27092,
                "like_and_view_counts_disabled": false,
                "comment_count": 318,
                "comments_disabled": null,
                "view_count": null,
                "id": "4009112900086468565_379895100",
                "original_height": 1350,
                "original_width": 1080,
                "ai_interactive_embodiment_attachment_style_info": null,
                "ai_label_info": null,
                "coauthor_producers": [],
                "longform_clip_metadata": null,
                "longform_title": null,
                "associated_clip_medias": null,
                "is_fb_only": null,
                "is_internal_only": null,
                "boosted_status": null,
                "boost_unavailable_identifier": null,
                "boost_unavailable_reason": null
              }
            },
            {
              "media": {
                "pk": "4007293362741801269",
                "accessibility_caption": null,
                "caption": {
                  "pk": "17908646370589784",
                  "text": "Legally speaking, the U.S. and most other countries consider nature as a resource for human use. But in Ecuador, the federal government has a mandate to prevent activities that “might lead to the extinction of species, the destruction of ecosystems and the permanent alteration of natural cycles.” Nature has rights, just like a person. Tap the link in bio to read more, via @natgeo.\n\nWriter: Bethany Brookshire (@beebrookshire)\nPhoto: Amanda Quezada (@amndaqr)"
                },
                "audience": null,
                "carousel_media_count": 4,
                "display_uri": null,
                "media_type": 8,
                "carousel_media": [
                  {
                    "image_versions2": {
                      "candidates": [
                        {
                          "height": 1350,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 1080
                        },
                        {
                          "height": 900,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 720
                        },
                        {
                          "height": 800,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 640
                        }
                      ]
                    },
                    "id": "4007293127508441428_11212745275",
                    "media_overlay_info": null
                  },
                  {
                    "image_versions2": {
                      "candidates": [
                        {
                          "height": 1350,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 1080
                        },
                        {
                          "height": 900,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 720
                        },
                        {
                          "height": 800,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 640
                        }
                      ]
                    },
                    "id": "4007293122366239247_11212745275",
                    "media_overlay_info": null
                  },
                  {
                    "image_versions2": {
                      "candidates": [
                        {
                          "height": 1350,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 1080
                        },
                        {
                          "height": 900,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 720
                        },
                        {
                          "height": 800,
                          "url": "https://scontent-bos5-1.cdninstagram.com/...",
                          "width": 640
                        }
                      ]
                    },
                    "id": "4007293124404693272_11212745275",
                    "media_overlay_info": null
                  }
                ],
                "image_versions2": {
                  "candidates": [
                    {
                      "height": 1350,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 1080
                    },
                    {
                      "height": 900,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 720
                    },
                    {
                      "height": 800,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 640
                    }
                  ]
                },
                "code": "DecxBT1AXE1",
                "media_cropping_info": null,
                "profile_grid_thumbnail_fitting_style": "UNSET",
                "media_overlay_info": null,
                "preview": null,
                "product_type": "carousel_container",
                "thumbnails": null,
                "timeline_pinned_user_ids": [],
                "upcoming_event": null,
                "user": {
                  "pk": "11212745275",
                  "username": "applenews",
                  "id": "11212745275",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  }
                },
                "media_notes": {
                  "items": []
                },
                "like_count": 11000,
                "like_and_view_counts_disabled": false,
                "comment_count": 20,
                "comments_disabled": null,
                "view_count": null,
                "id": "4007293362741801269_11212745275",
                "original_height": 1350,
                "original_width": 1080,
                "ai_interactive_embodiment_attachment_style_info": null,
                "ai_label_info": null,
                "coauthor_producers": [
                  {
                    "username": "amndaqr",
                    "aigm_account_label_info": {
                      "attribution_label_text": null,
                      "is_auto_detected": false,
                      "is_enabled": false,
                      "is_manually_enabled": false
                    },
                    "id": "458376011"
                  },
                  {
                    "username": "beebrookshire",
                    "aigm_account_label_info": {
                      "attribution_label_text": null,
                      "is_auto_detected": false,
                      "is_enabled": false,
                      "is_manually_enabled": false
                    },
                    "id": "2206544652"
                  }
                ],
                "longform_clip_metadata": null,
                "longform_title": null,
                "associated_clip_medias": null,
                "is_fb_only": null,
                "is_internal_only": null,
                "boosted_status": null,
                "boost_unavailable_identifier": null,
                "boost_unavailable_reason": null
              }
            },
            {
              "media": {
                "pk": "4004427064543093396",
                "accessibility_caption": null,
                "caption": {
                  "pk": "18119832071601195",
                  "text": "Don't show this to any birds, it would just confuse them.\n\n#AfricaEarthsWildHome is now streaming on @DisneyPlus and @hulu."
                },
                "audience": null,
                "carousel_media_count": null,
                "display_uri": null,
                "media_type": 2,
                "carousel_media": null,
                "image_versions2": {
                  "candidates": [
                    {
                      "height": 1920,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 1080
                    },
                    {
                      "height": 1280,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 720
                    },
                    {
                      "height": 1138,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 640
                    }
                  ]
                },
                "code": "DeSlTLnDSKU",
                "media_cropping_info": null,
                "profile_grid_thumbnail_fitting_style": "UNSET",
                "media_overlay_info": null,
                "preview": null,
                "product_type": "clips",
                "thumbnails": null,
                "timeline_pinned_user_ids": [],
                "upcoming_event": null,
                "user": {
                  "pk": "68012770661",
                  "username": "natgeofamily",
                  "id": "68012770661",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  }
                },
                "media_notes": {
                  "items": []
                },
                "like_count": 30653,
                "like_and_view_counts_disabled": false,
                "comment_count": 325,
                "comments_disabled": null,
                "view_count": null,
                "id": "4004427064543093396_68012770661",
                "original_height": 1920,
                "original_width": 1080,
                "ai_interactive_embodiment_attachment_style_info": null,
                "ai_label_info": null,
                "coauthor_producers": [
                  {
                    "username": "natgeotv",
                    "aigm_account_label_info": {
                      "attribution_label_text": null,
                      "is_auto_detected": false,
                      "is_enabled": false,
                      "is_manually_enabled": false
                    },
                    "id": "18091046"
                  }
                ],
                "longform_clip_metadata": null,
                "longform_title": null,
                "associated_clip_medias": null,
                "is_fb_only": null,
                "is_internal_only": null,
                "boosted_status": null,
                "boost_unavailable_identifier": null,
                "boost_unavailable_reason": null
              }
            }
          ],
          "repost_more_available": true,
          "repost_next_max_id": "AQHT0fTDPnMRAD_7fz_nQKFzKA3WGCS9J2dkJ6YZw4Aa_pijL7-W0M7Joi3x_P04S2S4VRWScxpbrZqzvoxi-eQA1g"
        },
        "id": "787132"
      }
    },
    "extensions": {
      "server_metadata": {
        "request_start_time_ms": 1792408761842,
        "time_at_flush_ms": 1792408762251
      },
      "is_final": true
    }
  },
  "next_page_id": "AQHT0fTDPnMRAD_7fz_nQKFzKA3WGCS9J2dkJ6YZw4Aa_pijL7-W0M7Joi3x_P04S2S4VRWScxpbrZqzvoxi-eQA1g"
}
```

</details>

---

### GET /g2/user/tagged

Web alternative to /v2/user/tag/medias with its own raw envelope. Returns a list of Media objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/tagged?user_id=787132"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/tagged",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/tagged?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "data": {
      "xdt_api__v1__usertags__user_id__feed_connection": {
        "edges": [
          {
            "node": {
              "pk": "1929261108986102451",
              "accessibility_caption": null,
              "caption": {
                "pk": "18006729967037433",
                "text": "Vardzia is a cave monastery site located in southern Georgia. It is excavated from the slopes of the Erusheti Mountain on the left side of the Kura River. Oh Georgia, I miss you when I look at these images 😭 #georgia #exploregeorgia #MavicPro\n.\n.\n.\n.\n.\n#mymavic #awesome_earthpix #collectivelycreate #exploretocreate #livefolk #beautifuldestinations #iglifecz #folkcreative #exklusive_shot #AGameOfTones #igerscz #discoverglobe #QueekyGrams #ourplanetdaily #adventureculture #welivetoexplore #stayandwander #dnescestujem #droneofficial #droneoftheday #dronesdaily #dji #fromwhereidrone #earthofficial #natgeo #MavicPro @beautifuldestinations @roamtheplanet @earthofficial @earthpix @folkmagazine @liveoutdoor.s @awesomeglobe @awesome.earth @djiglobal @fromwhereidrone @dronestagr.am @droneoftheday @droneofficial @earthstoke @livefolk @global_hotshotz @vzcomood @artofvisuals @majestic_earth_ @folkvibe @welivetoexplore @lastingvisuals @mountainsphoto @theglobewanderer @tentree @awesome.earth @awesomeglobe @ourplanetdaily"
              },
              "audience": null,
              "carousel_media_count": null,
              "display_uri": null,
              "media_type": 1,
              "carousel_media": null,
              "image_versions2": {
                "candidates": [
                  {
                    "height": 1334,
                    "url": "https://scontent-ord5-2.cdninstagram.com/...",
                    "width": 1080
                  },
                  {
                    "height": 889,
                    "url": "https://scontent-ord5-2.cdninstagram.com/...",
                    "width": 720
                  },
                  {
                    "height": 791,
                    "url": "https://scontent-ord5-2.cdninstagram.com/...",
                    "width": 640
                  }
                ]
              },
              "code": "BrGHMHIF8Kz",
              "media_cropping_info": null,
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "media_overlay_info": null,
              "preview": null,
              "product_type": "feed",
              "thumbnails": null,
              "timeline_pinned_user_ids": [],
              "upcoming_event": null,
              "user": {
                "pk": "429173",
                "username": "hynecheck",
                "id": "429173",
                "aigm_account_label_info": {
                  "attribution_label_text": null,
                  "is_auto_detected": false,
                  "is_enabled": false,
                  "is_manually_enabled": false
                }
              },
              "media_notes": {
                "items": []
              },
              "like_count": 14038,
              "like_and_view_counts_disabled": false,
              "boosted_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "comment_count": 580,
              "comments_disabled": null,
              "view_count": null,
              "id": "1929261108986102451_429173",
              "original_height": 1334,
              "original_width": 1080,
              "ai_interactive_embodiment_attachment_style_info": null,
              "ai_label_info": null,
              "coauthor_producers": [],
              "longform_clip_metadata": null,
              "longform_title": null,
              "associated_clip_medias": null,
              "is_fb_only": null,
              "is_internal_only": null,
              "__typename": "XDTMediaDict"
            },
            "cursor": null
          },
          {
            "node": {
              "pk": "1929229904589027835",
              "accessibility_caption": null,
              "caption": {
                "pk": "17989037887125917",
                "text": "No helmet needed once your on Cát Bà Island.\n.\nCát Bà Island || Vietnam\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\nShot on EOS T3i and SIGMA 85mm F1.4 EX DG HSM\nISO 100 | f/1.4 | 1/2000\n——\n#vietnam #vietnamese #vietnamesefood #vietnamflashback #vietnamesegirl #vietnamtravel #vietnamtrip #vietnamesehair #vietnamwar #vietnamesecuisine #vietnamflashbacks #vietnamesecoffee #vietnamfood #Canon #canonphotography #canonphoto #canon6d #canoneos #canonusa #canon70d #canon5dmarkiii #canon5d #canonaustralia #canonphotos #canon7d #canon60d #canon700d #canon5dmarkiv #canonphotographer #canoncanada"
              },
              "audience": null,
              "carousel_media_count": null,
              "display_uri": null,
              "media_type": 1,
              "carousel_media": null,
              "image_versions2": {
                "candidates": [
                  {
                    "height": 720,
                    "url": "https://scontent-ord5-1.cdninstagram.com/...",
                    "width": 1080
                  },
                  {
                    "height": 480,
                    "url": "https://scontent-ord5-1.cdninstagram.com/...",
                    "width": 720
                  },
                  {
                    "height": 427,
                    "url": "https://scontent-ord5-1.cdninstagram.com/...",
                    "width": 640
                  }
                ]
              },
              "code": "BrGAGBxFvn7",
              "media_cropping_info": null,
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "media_overlay_info": null,
              "preview": null,
              "product_type": "feed",
              "thumbnails": null,
              "timeline_pinned_user_ids": [],
              "upcoming_event": null,
              "user": {
                "pk": "276524869",
                "username": "samuellemieux",
                "id": "276524869",
                "aigm_account_label_info": {
                  "attribution_label_text": null,
                  "is_auto_detected": false,
                  "is_enabled": false,
                  "is_manually_enabled": false
                }
              },
              "media_notes": {
                "items": []
              },
              "like_count": 6180,
              "like_and_view_counts_disabled": false,
              "boosted_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "comment_count": 180,
              "comments_disabled": null,
              "view_count": null,
              "id": "1929229904589027835_276524869",
              "original_height": 720,
              "original_width": 1080,
              "ai_interactive_embodiment_attachment_style_info": null,
              "ai_label_info": null,
              "coauthor_producers": [],
              "longform_clip_metadata": null,
              "longform_title": null,
              "associated_clip_medias": null,
              "is_fb_only": null,
              "is_internal_only": null,
              "__typename": "XDTMediaDict"
            },
            "cursor": null
          },
          {
            "node": {
              "pk": "1929198769279088926",
              "accessibility_caption": null,
              "caption": {
                "pk": "17992565452118532",
                "text": "☀️Warme Sonnenstrahlen, herrliche Seeluft und weicher Sandstrand - erlebt den ewigen Sommer in Florida😍 Die rund 700 Kilometer lange Landzunge zwischen dem Atlantik und dem Golf von Mexiko wird auch Sunshine State genannt und wird seinem Namen auf jeden Fall gerecht - rund 300 Sonnentage im Jahr kann man in dem US-Bundeststaat genießen.🏝#mycanusa #sunshinestate #visitflorida #florida #exploremore #visittheusa"
              },
              "audience": null,
              "carousel_media_count": null,
              "display_uri": null,
              "media_type": 1,
              "carousel_media": null,
              "image_versions2": {
                "candidates": [
                  {
                    "height": 716,
                    "url": "https://scontent-ord5-2.cdninstagram.com/...",
                    "width": 1080
                  },
                  {
                    "height": 477,
                    "url": "https://scontent-ord5-2.cdninstagram.com/...",
                    "width": 720
                  },
                  {
                    "height": 424,
                    "url": "https://scontent-ord5-2.cdninstagram.com/...",
                    "width": 640
                  }
                ]
              },
              "code": "BrF5A8wADke",
              "media_cropping_info": null,
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "media_overlay_info": null,
              "preview": null,
              "product_type": "feed",
              "thumbnails": null,
              "timeline_pinned_user_ids": [],
              "upcoming_event": null,
              "user": {
                "pk": "1423130965",
                "username": "canusatouristik",
                "id": "1423130965",
                "aigm_account_label_info": {
                  "attribution_label_text": null,
                  "is_auto_detected": false,
                  "is_enabled": false,
                  "is_manually_enabled": false
                }
              },
              "media_notes": {
                "items": []
              },
              "like_count": 5571,
              "like_and_view_counts_disabled": false,
              "boosted_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "comment_count": 204,
              "comments_disabled": null,
              "view_count": null,
              "id": "1929198769279088926_1423130965",
              "original_height": 716,
              "original_width": 1080,
              "ai_interactive_embodiment_attachment_style_info": null,
              "ai_label_info": null,
              "coauthor_producers": [],
              "longform_clip_metadata": null,
              "longform_title": null,
              "associated_clip_medias": null,
              "is_fb_only": null,
              "is_internal_only": null,
              "__typename": "XDTMediaDict"
            },
            "cursor": null
          }
        ],
        "page_info": {
          "end_cursor": "1928051354388873282",
          "has_next_page": true,
          "has_previous_page": false,
          "start_cursor": null
        }
      }
    },
    "extensions": {
      "dtsg_token": "NAfzK5NH_znkfKyBkz9Emz0zWQlwQAIb9UMktr61udQHCkTJ19URDUg:17864970403026470:1794356780",
      "server_metadata": {
        "request_start_time_ms": 1794577630863,
        "time_at_flush_ms": 1794577631515
      },
      "is_final": true
    }
  },
  "next_page_id": "1928051354388873282"
}
```

</details>

---

### GET /gql/comment/likers/chunk

Get likers on a comment

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `comment_id` | string | No | Comment Id |
| `media_id` | string | No | Media Id |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/comment/likers/chunk?comment_id=17901801633335930&media_id=3776832898280228145"
    # Next page: add &end_cursor=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.comment_likers_chunk_gql(comment_id="17901801633335930", media_id="3776832898280228145")
    # Next page: cl.comment_likers_chunk_gql(comment_id="17901801633335930", media_id="3776832898280228145", end_cursor="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/comment/likers/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"comment_id": "17901801633335930", "media_id": "3776832898280228145"},
    )
    # Next page: add "end_cursor": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/comment/likers/chunk?comment_id=17901801633335930&media_id=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &end_cursor=... to URL
    ```

---

### GET /gql/highlight/by/id

Web alternative to /v2/highlight/by/id with its own raw envelope.

Items: `data.xdt_api__v1__feed__reels_media__connection.edges[].node.items`.
Web items carry fewer fields than mobile (about 60 instead of 100), and
`video_versions` have only `type` and `url`, no sizes. Serving-viewer data
is omitted. Returns a Highlight object.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Id |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/highlight/by/id?id=18085475671830440"
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/highlight/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "18085475671830440"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/highlight/by/id?id=18085475671830440",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "xdt_api__v1__feed__reels_media__connection": {
      "edges": [
        {
          "node": {
            "id": "highlight:18085475671830440",
            "items": [
              {
                "pk": "3773586006193708855",
                "id": "3773586006193708855_75885841119",
                "has_audio": true,
                "ai_label_info": null,
                "carousel_media": null,
                "code": "DReeHq0j583",
                "image_versions2": {
                  "candidates": [
                    {
                      "height": 1138,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/588154318_728190939725494_5950880813983757081_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=109&_nc_map=urlgen_bucketless&ig_cache_key=Mzc3MzU4NjAwNjE5MzcwODg1NQ%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjY0MC5zZHIudmlkZW9fZGVmYXVsdF9jb3Zlcl9mcmFtZS5DMyJ9&_nc_ohc=fA7cn3CKZ_EQ7kNvwH71R3O&_nc_oc=AdpMzQyvdm3b268rgaZOEsUiDI0ZGOKOul20wQYfLdZBG-bj5-_0VbwsJIebzRJ5kS0&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQMUkQU2l2m5JAKVYCC6q_YxuDKRPyzKOeXCgmuXg9x1GQ&oe=6ADBB69B",
                      "width": 640
                    },
                    {
                      "height": 854,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/588154318_728190939725494_5950880813983757081_n.jpg?stp=dst-jpg_e15_p480x480_tt6&_nc_cat=109&_nc_map=urlgen_bucketless&ig_cache_key=Mzc3MzU4NjAwNjE5MzcwODg1NQ%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjY0MC5zZHIudmlkZW9fZGVmYXVsdF9jb3Zlcl9mcmFtZS5DMyJ9&_nc_ohc=fA7cn3CKZ_EQ7kNvwH71R3O&_nc_oc=AdpMzQyvdm3b268rgaZOEsUiDI0ZGOKOul20wQYfLdZBG-bj5-_0VbwsJIebzRJ5kS0&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQPIqTjutmT2JBmuuUG1xidOFmGeg3xJZ8F1o7A8-rwq9g&oe=6ADBB69B",
                      "width": 480
                    },
                    {
                      "height": 569,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/588154318_728190939725494_5950880813983757081_n.jpg?stp=dst-jpg_e15_p320x320_tt6&_nc_cat=109&_nc_map=urlgen_bucketless&ig_cache_key=Mzc3MzU4NjAwNjE5MzcwODg1NQ%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjY0MC5zZHIudmlkZW9fZGVmYXVsdF9jb3Zlcl9mcmFtZS5DMyJ9&_nc_ohc=fA7cn3CKZ_EQ7kNvwH71R3O&_nc_oc=AdpMzQyvdm3b268rgaZOEsUiDI0ZGOKOul20wQYfLdZBG-bj5-_0VbwsJIebzRJ5kS0&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQMFzhcY4Tytk_ByGCXlIKsd7NTl_6TJ3SPIHw4ynouq-Q&oe=6ADBB69B",
                      "width": 320
                    }
                  ]
                },
                "original_width": 1076,
                "original_height": 1914,
                "taken_at": 1764066518,
                "is_dash_eligible": 1,
                "number_of_qualities": 4,
                "video_versions": [
                  {
                    "type": 101,
                    "url": "https://instagram.fsjc1-4.fna.fbcdn.net/o1/v/t2/f2/m78/AQOUjhHv0lGqQdnEa9pFVkGCLHQivW23hFrzQ-TB2B3PJmkSnN-NxgSpslUdeQJ8KwoJqD6eZR_OPbq3LL9dHr0zmBEyTbnCf9Qj034.mp4?_nc_cat=109&_nc_oc=AdpxBRtf_goHnMO0ATzAskY1O8YuJqh2qjg-oVMkAbTPgWkk4WkGPispwEiFrsvRbAQ&_nc_sid=5e9851&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_ohc=kqhoSKnDbzoQ7kNvwHlSjXM&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5JTlNUQUdSQU0uU1RPUlkuQzMuNzE2LmRhc2hfYmFzZWxpbmVfMV92MSIsInhwdl9hc3NldF9pZCI6ODU0MTY0MTcwMzQzODg4LCJhc3NldF9hZ2VfZGF5cyI6MzI4LCJ2aV91c2VjYXNlX2lkIjoxMDgyNiwiZHVyYXRpb25fcyI6MjAsIndhdGNoX3RpbWVfcyI6MTM5MTksInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&vs=7c7b1bf68b739e99&_nc_vs=HBksFQIYUWlnX3hwdl9wbGFjZW1lbnRfcGVybWFuZW50X3YyL0U3NDE5QTczMkI3OTAyNjhDRDkzMkFBQTdDNkM2RUExX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhHaWdfeHB2X3JlZWxzX3Blcm1hbmVudF9zcl9wcm9kLzIyMzE2MDE3MDM5ODU4MzBfMjY0MTYyNDkzODUxMzg1OTQ3NS5tcDQVAgLIARIAKAAYABsCiAd1c2Vfb2lsATEScHJvZ3Jlc3NpdmVfcmVjaXBlATEVAAAmoJeg__K2hAMVAigCQzMsF0A0CHKwIMScGBJkYXNoX2Jhc2VsaW5lXzFfdjERAHXoB2WUqQEA&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&_nc_map=urlgen_bucketless&_nc_zt=28&oh=00_AQOI9ghfaBi19z5F4q3Idk9BgcajLkD6Shpq24k2MhPuyQ&oe=6AD7DB62"
                  }
                ],
                "media_type": 2,
                "visual_comment_reply_sticker_info": null,
                "story_hashtags": null,
                "story_locations": null,
                "text_post_share_to_ig_story_stickers": null,
                "story_countdowns": null,
                "story_questions": null,
                "story_sliders": null,
                "link": null,
                "video_duration": 20.038,
                "custom_list_info": null,
                "is_story_edited": false,
                "product_type": "story",
                "reshared_story_media_author": null,
                "audience": null,
                "has_liked": null,
                "viewer_count": null,
                "viewers": [],
                "can_reshare": true,
                "story_music_stickers": [
                  {
                    "music_asset_info": {
                      "should_mute_audio": false,
                      "should_mute_audio_reason": "",
                      "title": "شو حلوة عيونك (feat. U)",
                      "display_artist": "زيد فيصل"
                    },
                    "id": "18557379073030905"
                  }
                ],
                "user": {
                  "pk": "75885841119",
                  "id": "75885841119",
                  "is_ai_user": null,
                  "aigm_account_label_info": {
                    "is_enabled": false
                  },
                  "instagram_pk": "75885841119",
                  "interop_messaging_user_fbid": "17843112720529120"
                },
                "inventory_source": null,
                "carousel_media_count": null,
                "media_overlay_info": null,
                "caption": null,
                "accessibility_caption": null,
                "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMTdjYTJhNjQtNzFiZC00ZWUyLTkwZWItZTQ1NTBkNTZmMWJmMzc3MzU4NjAwNjE5MzcwODg1NSIsInNlcnZlcl90b2tlbiI6IjE3OTI0MDg3NzQ2NTd8Mzc3MzU4NjAwNjE5MzcwODg1NXwxODE1MjkyMTUxNHwxMmJlNGRhNmE1NDFhYjhmYzEwZjUwYjFmNDU5ZTEyNGEzNDIwNWZiNjQyYzBiYzgwYmYwNDIyZTc3NTc3YTI1In0sInNpZ25hdHVyZSI6IiJ9",
                "story_bloks_stickers": null,
                "story_link_stickers": null,
                "story_bloks_tappables": null,
                "story_feed_media": null,
                "story_cta": null,
                "reel_media_background": null,
                "preview": null,
                "is_paid_partnership": false,
                "sponsor_tags": null,
                "wearable_attribution_info": null,
                "story_app_attribution": null,
                "has_translation": false,
                "boosted_status": null,
                "can_see_insights_as_brand": false,
                "boost_unavailable_identifier": null,
                "boost_unavailable_reason": null,
                "can_viewer_reshare": null,
                "expiring_at": 1764152918,
                "ig_media_sharing_disabled": false,
                "sharing_friction_info": {
                  "should_have_sharing_friction": false,
                  "bloks_app_url": null
                },
                "can_reply": true,
                "__typename": "XDTMediaDict"
              },
              {
                "pk": "3777842407359360460",
                "id": "3777842407359360460_75885841119",
                "has_audio": true,
                "ai_label_info": null,
                "carousel_media": null,
                "code": "DRtl6dUD63M",
                "image_versions2": {
                  "candidates": [
                    {
                      "height": 1136,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/590817360_4261825877472089_6574561034849492592_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=104&_nc_map=urlgen_bucketless&ig_cache_key=Mzc3Nzg0MjQwNzM1OTM2MDQ2MA%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjY0MC5zZHIudmlkZW9fZGVmYXVsdF9jb3Zlcl9mcmFtZS5DMyJ9&_nc_ohc=0AJKH1q2PLoQ7kNvwHS43sN&_nc_oc=AdqW6MW79kqrBTnM6tST9Gd89mwifnrTbjZwhz-KrKHn13vx08xVCfF33M_q8wOe2TA&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQOU6695jgdHYY64U4Vr2mVFfq2sL-FPNN33OpO9cS0vlg&oe=6ADBCE13",
                      "width": 640
                    },
                    {
                      "height": 852,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/590817360_4261825877472089_6574561034849492592_n.jpg?stp=dst-jpg_e15_p480x480_tt6&_nc_cat=104&_nc_map=urlgen_bucketless&ig_cache_key=Mzc3Nzg0MjQwNzM1OTM2MDQ2MA%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjY0MC5zZHIudmlkZW9fZGVmYXVsdF9jb3Zlcl9mcmFtZS5DMyJ9&_nc_ohc=0AJKH1q2PLoQ7kNvwHS43sN&_nc_oc=AdqW6MW79kqrBTnM6tST9Gd89mwifnrTbjZwhz-KrKHn13vx08xVCfF33M_q8wOe2TA&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQPRvL0ag7cKWxb-nJKM5g5I_0SksQr0__Xoa-NDO4J9cg&oe=6ADBCE13",
                      "width": 480
                    },
                    {
                      "height": 568,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/590817360_4261825877472089_6574561034849492592_n.jpg?stp=dst-jpg_e15_p320x320_tt6&_nc_cat=104&_nc_map=urlgen_bucketless&ig_cache_key=Mzc3Nzg0MjQwNzM1OTM2MDQ2MA%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjY0MC5zZHIudmlkZW9fZGVmYXVsdF9jb3Zlcl9mcmFtZS5DMyJ9&_nc_ohc=0AJKH1q2PLoQ7kNvwHS43sN&_nc_oc=AdqW6MW79kqrBTnM6tST9Gd89mwifnrTbjZwhz-KrKHn13vx08xVCfF33M_q8wOe2TA&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQPifJilM4T9r-Xp1eY7coXR7oU1FxK2sNAh9R409RtSeg&oe=6ADBCE13",
                      "width": 320
                    }
                  ]
                },
                "original_width": 1080,
                "original_height": 1920,
                "taken_at": 1764573919,
                "is_dash_eligible": 1,
                "number_of_qualities": 4,
                "video_versions": [
                  {
                    "type": 101,
                    "url": "https://instagram.fsjc1-4.fna.fbcdn.net/o1/v/t2/f2/m78/AQPogiv6WD6dMmWOJ_YW-LgacqrkNvV8cYZAau51wre-UFCvuX81LaE8kmXADoKcwwE98LmuPz-tul8-6PRuf_5E0FNXSDS8X3ib7IQ.mp4?_nc_cat=101&_nc_oc=Adq9R1vWZ4NxHmgxF-OTelsFiVQBeg00hydO3wWhohg13SPD_ba3YGcSYiwo_0x6xhc&_nc_sid=5e9851&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_ohc=C0QgozySxokQ7kNvwH58mvh&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5JTlNUQUdSQU0uU1RPUlkuQzMuNzIwLmRhc2hfYmFzZWxpbmVfMV92MSIsInhwdl9hc3NldF9pZCI6ODU2NDI1MzczNjM5MDI0LCJhc3NldF9hZ2VfZGF5cyI6MzIyLCJ2aV91c2VjYXNlX2lkIjoxMDgyNiwiZHVyYXRpb25fcyI6MjAsIndhdGNoX3RpbWVfcyI6NzU3NCwidXJsZ2VuX3NvdXJjZSI6Ind3dyJ9&ccb=17-1&vs=5ba3ca65d9a21c06&_nc_vs=HBksFQIYUWlnX3hwdl9wbGFjZW1lbnRfcGVybWFuZW50X3YyLzMzNEEyQjRCMkE5QzY5RkEwNDcxNzQ0MDgwMEY5QjgwX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhg6cGFzc3Rocm91Z2hfZXZlcnN0b3JlL0dDLThVQ015Zm1ramNCSURBUEVkdG94a2hsTk9iamxRQVFBRhUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbgheGiwrqFAxUCKAJDMywXQDQIcrAgxJwYEmRhc2hfYmFzZWxpbmVfMV92MREAdegHZZSpAQA&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&_nc_map=urlgen_bucketless&_nc_zt=28&oh=00_AQMSRyDCCNlL5G_oZui0y_9jGAU_5prICV23Qp0fPuSlsg&oe=6AD7E172"
                  }
                ],
                "media_type": 2,
                "visual_comment_reply_sticker_info": null,
                "story_hashtags": null,
                "story_locations": null,
                "text_post_share_to_ig_story_stickers": null,
                "story_countdowns": null,
                "story_questions": null,
                "story_sliders": null,
                "link": null,
                "video_duration": 20.038,
                "custom_list_info": null,
                "is_story_edited": false,
                "product_type": "story",
                "reshared_story_media_author": null,
                "audience": null,
                "has_liked": null,
                "viewer_count": null,
                "viewers": [],
                "can_reshare": true,
                "story_music_stickers": [
                  {
                    "music_asset_info": {
                      "should_mute_audio": false,
                      "should_mute_audio_reason": "",
                      "title": "I Wanna Be",
                      "display_artist": "Jeamy Smith"
                    },
                    "id": "18067356152114001"
                  }
                ],
                "user": {
                  "pk": "75885841119",
                  "id": "75885841119",
                  "is_ai_user": null,
                  "aigm_account_label_info": {
                    "is_enabled": false
                  },
                  "instagram_pk": "75885841119",
                  "interop_messaging_user_fbid": "17843112720529120"
                },
                "inventory_source": null,
                "carousel_media_count": null,
                "media_overlay_info": null,
                "caption": null,
                "accessibility_caption": null,
                "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMTdjYTJhNjQtNzFiZC00ZWUyLTkwZWItZTQ1NTBkNTZmMWJmMzc3Nzg0MjQwNzM1OTM2MDQ2MCIsInNlcnZlcl90b2tlbiI6IjE3OTI0MDg3NzQ2NTd8Mzc3Nzg0MjQwNzM1OTM2MDQ2MHwxODE1MjkyMTUxNHxhZGQyZmRjMTQ1ZWRmNTc5ZjQ4NWY1MTdkNWEwZjgzZjMyOGMyMTQ2ZDMxYmJlYjBkNTAwNzI2NTYyMDcwNTYyIn0sInNpZ25hdHVyZSI6IiJ9",
                "story_bloks_stickers": null,
                "story_link_stickers": null,
                "story_bloks_tappables": null,
                "story_feed_media": null,
                "story_cta": null,
                "reel_media_background": null,
                "preview": null,
                "is_paid_partnership": false,
                "sponsor_tags": null,
                "wearable_attribution_info": null,
                "story_app_attribution": null,
                "has_translation": false,
                "boosted_status": null,
                "can_see_insights_as_brand": false,
                "boost_unavailable_identifier": null,
                "boost_unavailable_reason": null,
                "can_viewer_reshare": null,
                "expiring_at": 1764660319,
                "ig_media_sharing_disabled": false,
                "sharing_friction_info": {
                  "should_have_sharing_friction": false,
                  "bloks_app_url": null
                },
                "can_reply": true,
                "__typename": "XDTMediaDict"
              },
              {
                "pk": "3781662754219164838",
                "id": "3781662754219164838_75885841119",
                "has_audio": true,
                "ai_label_info": null,
                "carousel_media": null,
                "code": "DR7Kj0ljwSm",
                "image_versions2": {
                  "candidates": [
                    {
                      "height": 1920,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-15/589180754_17865497277529120_762840569170618060_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=108&_nc_map=urlgen_bucketless&ig_cache_key=Mzc4MTY2Mjc1NDIxOTE2NDgzOA%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjEwODAuc2RyLnZpZGVvX2RlZmF1bHRfY292ZXJfZnJhbWUuQzMifQ%3D%3D&_nc_ohc=BwtdAcU2--cQ7kNvwGzH9WW&_nc_oc=Adp3SVzqlf8SAscdYHEiGAFXffeakWuXN6TCGzHMYYkvkW8Y65G1MfBCexlfOhJaCb8&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQNibb6rYqI2PtW8-kpqXrVZSmNuL-XtMzduwTa90z9hFg&oe=6ADBE0DD",
                      "width": 1080
                    },
                    {
                      "height": 1280,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-15/589180754_17865497277529120_762840569170618060_n.jpg?stp=dst-jpg_e35_p720x720_sh2.08_tt6&_nc_cat=108&_nc_map=urlgen_bucketless&ig_cache_key=Mzc4MTY2Mjc1NDIxOTE2NDgzOA%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjEwODAuc2RyLnZpZGVvX2RlZmF1bHRfY292ZXJfZnJhbWUuQzMifQ%3D%3D&_nc_ohc=BwtdAcU2--cQ7kNvwGzH9WW&_nc_oc=Adp3SVzqlf8SAscdYHEiGAFXffeakWuXN6TCGzHMYYkvkW8Y65G1MfBCexlfOhJaCb8&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQNtmletzltAYv0UF6-7OUDG4V8g8OwKDFQe_ZkiX2dj5Q&oe=6ADBE0DD",
                      "width": 720
                    },
                    {
                      "height": 1138,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-15/589180754_17865497277529120_762840569170618060_n.jpg?stp=dst-jpg_e35_p640x640_sh2.08_tt6&_nc_cat=108&_nc_map=urlgen_bucketless&ig_cache_key=Mzc4MTY2Mjc1NDIxOTE2NDgzOA%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjEwODAuc2RyLnZpZGVvX2RlZmF1bHRfY292ZXJfZnJhbWUuQzMifQ%3D%3D&_nc_ohc=BwtdAcU2--cQ7kNvwGzH9WW&_nc_oc=Adp3SVzqlf8SAscdYHEiGAFXffeakWuXN6TCGzHMYYkvkW8Y65G1MfBCexlfOhJaCb8&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQOC2y3uHFPvPFDoeR6tG6r8stA-WQ9WChDbwPkTUp8zfA&oe=6ADBE0DD",
                      "width": 640
                    }
                  ]
                },
                "original_width": 720,
                "original_height": 1280,
                "taken_at": 1765029351,
                "is_dash_eligible": 1,
                "number_of_qualities": 2,
                "video_versions": [
                  {
                    "type": 101,
                    "url": "https://instagram.fsjc1-4.fna.fbcdn.net/o1/v/t2/f2/m367/AQME0hIlcbFDs4o0lZftSiyZuiATBBVIVKbrizB_x00a8WtDJ_TO4OuSoI87SUQk4lwDHmr4XfsKFboq_g6E_RduvlcKW4THyoL94Yk.mp4?_nc_cat=101&_nc_oc=Adq-5hxPSKc8LMc6Jlum1sS6u1Ab4CIuYvqFNG5v9If6XOkomL-X8oDBqrXvA0wkD_8&_nc_sid=5e9851&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_ohc=mq0qpxajyoEQ7kNvwEBCLBp&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5JTlNUQUdSQU0uU1RPUlkuQzMuNzIwLmRhc2hfYmFzZWxpbmVfMV92MSIsInhwdl9hc3NldF9pZCI6MTIyMDExNTMzOTk3OTU2MCwiYXNzZXRfYWdlX2RheXMiOjMxNiwidmlfdXNlY2FzZV9pZCI6MTA4MjYsImR1cmF0aW9uX3MiOjIwLCJ3YXRjaF90aW1lX3MiOjU5MjEsInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&vs=c554711c53aef020&_nc_vs=HBksFQIYQGlnX2VwaGVtZXJhbC8xMTRFREEwM0Q2QjA4MjEzMDcxNzIzMEZCNDE3MkZCM192aWRlb19kYXNoaW5pdC5tcDQVAALIARIAFQIYOnBhc3N0aHJvdWdoX2V2ZXJzdG9yZS9HQkNwYUNPQ1NzOTVHUVlEQUNMUnl0SHNkNWNXYmpsUUFRQUYVAgLIARIAKAAYABsCiAd1c2Vfb2lsATEScHJvZ3Jlc3NpdmVfcmVjaXBlATEVAAAm0Kzl1ofsqgQVAigCQzMsF0A0AAAAAAAAGBJkYXNoX2Jhc2VsaW5lXzFfdjERAHXoB2WUqQEA&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&_nc_map=urlgen_bucketless&_nc_zt=28&oh=00_AQNF8SQssL4XIM6FROSWveySag6b0mqTSh_V1_r4-lt-Tw&oe=6ADBD336"
                  }
                ],
                "media_type": 2,
                "visual_comment_reply_sticker_info": null,
                "story_hashtags": null,
                "story_locations": null,
                "text_post_share_to_ig_story_stickers": null,
                "story_countdowns": null,
                "story_questions": null,
                "story_sliders": null,
                "link": null,
                "video_duration": 20.015,
                "custom_list_info": null,
                "is_story_edited": false,
                "product_type": "story",
                "reshared_story_media_author": null,
                "audience": null,
                "has_liked": null,
                "viewer_count": null,
                "viewers": [],
                "can_reshare": true,
                "story_music_stickers": [
                  {
                    "music_asset_info": {
                      "should_mute_audio": false,
                      "should_mute_audio_reason": "",
                      "title": "Teabet Menak",
                      "display_artist": "Elissa"
                    },
                    "id": "18086657872999177"
                  }
                ],
                "user": {
                  "pk": "75885841119",
                  "id": "75885841119",
                  "is_ai_user": null,
                  "aigm_account_label_info": {
                    "is_enabled": false
                  },
                  "instagram_pk": "75885841119",
                  "interop_messaging_user_fbid": "17843112720529120"
                },
                "inventory_source": null,
                "carousel_media_count": null,
                "media_overlay_info": null,
                "caption": null,
                "accessibility_caption": null,
                "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMTdjYTJhNjQtNzFiZC00ZWUyLTkwZWItZTQ1NTBkNTZmMWJmMzc4MTY2Mjc1NDIxOTE2NDgzOCIsInNlcnZlcl90b2tlbiI6IjE3OTI0MDg3NzQ2NTd8Mzc4MTY2Mjc1NDIxOTE2NDgzOHwxODE1MjkyMTUxNHw5OWU2ZmQ2MmU4ZWI0NDFlZGVlMGRhODIyMmJhMzZmZjUwZjk1NGQ1MDExM2NiZDdhOTM4ZGE0MzFkMTM1ODVkIn0sInNpZ25hdHVyZSI6IiJ9",
                "story_bloks_stickers": null,
                "story_link_stickers": null,
                "story_bloks_tappables": null,
                "story_feed_media": null,
                "story_cta": null,
                "reel_media_background": null,
                "preview": null,
                "is_paid_partnership": false,
                "sponsor_tags": null,
                "wearable_attribution_info": null,
                "story_app_attribution": null,
                "has_translation": false,
                "boosted_status": null,
                "can_see_insights_as_brand": false,
                "boost_unavailable_identifier": null,
                "boost_unavailable_reason": null,
                "can_viewer_reshare": null,
                "expiring_at": 1765115751,
                "ig_media_sharing_disabled": false,
                "sharing_friction_info": {
                  "should_have_sharing_friction": false,
                  "bloks_app_url": null
                },
                "can_reply": true,
                "__typename": "XDTMediaDict"
              }
            ],
            "unviewable_authors_infos": [],
            "user": {
              "__typename": "XDTUserDict",
              "pk": "75885841119",
              "id": "75885841119",
              "interop_messaging_user_fbid": "17843112720529120",
              "username": "salwaaa_ki",
              "profile_pic_url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-19/849772612_17917312242529120_6052971261470192571_n.jpg?stp=dst-jpg_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDgwLmMyIn0&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_cat=1&_nc_oc=Q6cZ2gE901Gy4liQhL8fI2hM5Y1TBK0Dfqr99assYVxqpiSobjyT3bniGyn8r9mSaOLwzLE&_nc_ohc=74EpWOxEWnsQ7kNvwGLFuob&_nc_gid=U9xilmc17p3MgCh8pf4uyg&edm=APs17CUBAAAA&ccb=7-5&oh=00_AQOHIlBxcFvKBmH6Ms6nGu5DgVp4ClLp2OUTIozuJoxwkA&oe=6ADBB5B1&_nc_sid=10d13b",
              "is_private": false,
              "user_id": "75885841119",
              "is_verified": true,
              "aigm_account_label_info": {
                "attribution_label_text": null,
                "is_auto_detected": false,
                "is_enabled": false,
                "is_manually_enabled": false
              },
              "transparency_label": null,
              "transparency_product": null,
              "transparency_product_enabled": false
            },
            "seen": null,
            "reel_type": "highlight_reel",
            "cover_media": {
              "cropped_image_version": {
                "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-15/788574778_17909700327529120_54279256402145556_n.jpg?stp=c0.513.1080.1081a_dst-jpg_e15_s150x150_tt6&_nc_cat=103&_nc_map=urlgen_bucketless&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IlNUT1JZLnhwaWRzLjEwODAuc2RyLnZpZGVvX2RlZmF1bHRfY292ZXJfZnJhbWUuQzMifQ%3D%3D&_nc_ohc=lmC_8cIncj8Q7kNvwEI9g4i&_nc_oc=Adru8hMOPAJRM5ya16EKVuy-OtnHdIV5hPowLA4mMA2sMVf5Ppch3ozDW2XYo-E8dUw&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=U9xilmc17p3MgCh8pf4uyg&_nc_ss=706a8&oh=00_AQPKc4iSpsd5hr557iTlStRliWcTvLjKSvlGzX5yAVmfPw&oe=6ADBB71C"
              },
              "full_image_version": null
            },
            "title": "me 🦋",
            "can_reshare": true,
            "latest_reel_media": 1788954910,
            "muted": null,
            "__typename": "XDTReelDict"
          },
          "cursor": null
        }
      ],
      "page_info": {
        "end_cursor": "highlight:18085475671830440",
        "has_next_page": false,
        "has_previous_page": false,
        "start_cursor": "highlight:18085475671830440"
      }
    }
  },
  "extensions": {
    "server_metadata": {
      "request_start_time_ms": 1792408772738,
      "time_at_flush_ms": 1792408775619
    },
    "is_final": true
  }
}
```

</details>

---

### GET /gql/media/clips_metadata

Returns clips metadata (audio/music/appreciation) for up to 10 medias

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `media_ids` | array | No | Media Ids |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/media/clips_metadata?media_ids=3973791230319739409"
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/media/clips_metadata",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"media_ids": "3973791230319739409"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/media/clips_metadata?media_ids=3973791230319739409",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "__typename": "Query",
    "strong_id__": null,
    "1$multifetch__XDTMediaDict(ids:$media_ids)": [
      {
        "node": {
          "__typename": "XDTMediaDict",
          "strong_id__": "3973791230319739409_5879465547",
          "id": "3973791230319739409_5879465547",
          "is_fulfilled__(name:\"XDTMediaDict\")": true,
          "clips_metadata": {
            "content_appreciation_info": {
              "enabled": true,
              "entry_point_container": {
                "comment": {
                  "action_type": "gifting"
                },
                "pill": {
                  "action_type": "gifting",
                  "priority": 1
                }
              }
            },
            "music_info": {
              "music_asset_info": {
                "audio_asset_id": "550901680308919",
                "audio_cluster_id": "3359219667728116",
                "cover_artwork_thumbnail_uri": "https://scontent-iad3-1.cdninstagram.com/...",
                "cover_artwork_uri": "https://scontent-iad3-1.cdninstagram.com/...",
                "display_artist": "Kevin MacLeod, Kevin",
                "duration_in_ms": 125000,
                "id": "550901680308919",
                "title": "Monkeys Spinning Monkeys",
                "allows_saving": false,
                "is_explicit": false
              },
              "music_consumption_info": {
                "audio_asset_start_time_in_ms": 1500,
                "ig_artist": null,
                "is_bookmarked": false,
                "is_trending_in_clips": true,
                "overlap_duration_in_ms": 60000,
                "should_mute_audio": false,
                "trend_rank": null,
                "placeholder_profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
                "should_mute_audio_reason": ""
              }
            },
            "original_sound_info": null
          }
        }
      }
    ]
  },
  "extensions": {
    "is_final": true,
    "server_metadata": {
      "request_start_time_ms": 1788440701521,
      "time_at_flush_ms": 1788440701964
    }
  },
  "status": "ok"
}
```

</details>

---

### GET /gql/media/likers

Get likers on a media (paging is unavailable on this endpoint).

The upstream response omits friendship_status.muting and
friendship_status.is_muting_reel. Returns a list of User objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `media_id` | string | Yes | Media Id |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/media/likers?media_id=3776832898280228145"
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.media_likers_gql(media_id="3776832898280228145")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/media/likers",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"media_id": "3776832898280228145"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/media/likers?media_id=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
[
  {
    "pk": "2228799241",
    "__typename": "XDTUserDict",
    "username": "miftasya._",
    "full_name": "Mifta D. Syafira",
    "profile_pic_url": "https://scontent-lhr6-1.cdninstagram.com/...",
    "is_verified": false,
    "social_context": null,
    "supervision_info": null,
    "id": "2228799241"
  },
  {
    "pk": "277099018",
    "__typename": "XDTUserDict",
    "username": "nikki_says_meow",
    "full_name": "Nikki Gosal",
    "profile_pic_url": "https://scontent-lhr8-2.cdninstagram.com/...",
    "is_verified": false,
    "social_context": null,
    "supervision_info": null,
    "id": "277099018"
  },
  {
    "pk": "3992818700",
    "__typename": "XDTUserDict",
    "username": "linethquirurgica",
    "full_name": "Lineth García González",
    "profile_pic_url": "https://scontent-lhr8-1.cdninstagram.com/...",
    "is_verified": false,
    "social_context": null,
    "supervision_info": null,
    "id": "3992818700"
  }
]
```

</details>

---

### GET /gql/media/usertags

Returns users tagged in the video. You can pass up to 10 media ids

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `media_ids` | array | No | Media Ids |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/media/usertags?media_ids=3776832898280228145"
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.media_usertags_gql(media_ids="3776832898280228145")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/media/usertags",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"media_ids": "3776832898280228145"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/media/usertags?media_ids=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "__typename": "Query",
    "strong_id__": null,
    "1$multifetch__XDTMediaDict(ids:$media_ids)": [
      {
        "node": {
          "__typename": "XDTMediaDict",
          "strong_id__": "3776832898280228145_787132",
          "id": "3776832898280228145_787132",
          "usertags": null
        }
      }
    ]
  },
  "extensions": {
    "server_metadata": {
      "request_start_time_ms": 1775669085934,
      "time_at_flush_ms": 1775669085965
    },
    "is_final": true
  }
}
```

</details>

---

### GET /gql/topsearch

Search top content by keyword.

Returns top accounts AND top media interleaved in one stream —
discriminate by `__typename` (`XDTUserDict` / `XDTMediaDict`).

`flat=true` returns flat `items[]` instead of `stream_rows`.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Query |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `flat` | boolean | No | Flatten stream_rows into a single items[] list |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/topsearch?query=natgeo"
    # Next page: add &end_cursor=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.topsearch_gql(query="natgeo")
    # Next page: cl.topsearch_gql(query="natgeo", end_cursor="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/topsearch",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
    )
    # Next page: add "end_cursor": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/topsearch?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &end_cursor=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "stream_rows": [
    {
      "data": {
        "__typename": "Query",
        "strong_id__": null,
        "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_enabled,\"is_pagination_request\":$is_pagination_request,\"journey_session_id\":$journey_session_id,\"post_id\":$post_id,\"query\":$query,\"requested_unit_types\":$requested_unit_types,\"search_session_id\":$search_session_id,\"serp_origination_context\":$serp_origination_context,\"serp_session_id\":$serp_session_id,\"turn_id\":$turn_id})": {
          "edges": [
            {
              "__typename": "XDTTopSerpGraphQLConnectionEdge",
              "strong_id__": null,
              "node": {
                "__typename": "XDTTopSerpMetaAIHCMUnit",
                "strong_id__": null,
                "is_fulfilled__(name:\"XDTTopSerpUnitInterface\")": true,
                "unit_type": "META_AI_HCM",
                "is_fulfilled__(name:\"XDTTopSerpMetaAIHCMUnit\")": true
              },
              "cursor": null
            }
          ]
        }
      },
      "extensions": {
        "is_final": false,
        "server_metadata": {
          "request_start_time_ms": 1775669295929,
          "time_at_flush_ms": 1775669296099
        }
      },
      "status": "ok"
    },
    {
      "path": [
        "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_enabled,\"is_pagination_request\":$is_pagination_request,\"journey_session_id\":$journey_session_id,\"post_id\":$post_id,\"query\":$query,\"requested_unit_types\":$requested_unit_types,\"search_session_id\":$search_session_id,\"serp_origination_context\":$serp_origination_context,\"serp_session_id\":$serp_session_id,\"turn_id\":$turn_id})",
        "edges",
        0
      ],
      "label": "TopSerpMetaAIHCMFragment__force_flush",
      "data": {
        "is_fulfilled__(name:\"XDTTopSerpMetaAIHCMUnit\")": true,
        "1$meta_ai_hcm(hcm_request_data:{\"entrypoint\":$hcm_entrypoint})": [
          {
            "is_fulfilled__(name:\"XDTMetaAIHCMCompletion\")": true,
            "status": "FETCHING",
            "text_response_id": null,
            "text": null,
            "text_request_id": null,
            "replacement_text": null,
            "is_final_text_chunk": false,
            "module_type": "RESPONSE",
            "prompts_display_behavior": "HIDE_BEHIND_SEE_MORE",
            "search_plugin_response": null,
            "prompts": null,
            "entities": null,
            "debug_information": null
          }
        ]
      },
      "extensions": {
        "is_final": false
      }
    },
    [
      {
        "path": [
          "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_enabled,\"is_pagination_request\":$is_pagination_request,\"journey_session_id\":$journey_session_id,\"post_id\":$post_id,\"query\":$query,\"requested_unit_types\":$requested_unit_types,\"search_session_id\":$search_session_id,\"serp_origination_context\":$serp_origination_context,\"serp_session_id\":$serp_session_id,\"turn_id\":$turn_id})",
          "edges",
          1
        ],
        "label": "units",
        "data": {
          "__typename": "XDTTopSerpGraphQLConnectionEdge",
          "strong_id__": null,
          "node": {
            "__typename": "XDTTopSerpHeaderUnit",
            "strong_id__": null,
            "is_fulfilled__(name:\"XDTTopSerpUnitInterface\")": true,
            "unit_type": "HEADER",
            "is_fulfilled__(name:\"XDTTopSerpHeaderUnit\")": true,
            "header": "Accounts"
          },
          "cursor": null
        },
        "extensions": {
          "is_final": false,
          "fulfilled_payloads": [
            {
              "label": "TopSerpHeaderFragment__force_flush",
              "path": [
                "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_enabled,\"is_pagination_request\":$is_pagination_request,\"journey_session_id\":$journey_session_id,\"post_id\":$post_id,\"query\":$query,\"requested_unit_types\":$requested_unit_types,\"search_session_id\":$search_session_id,\"serp_origination_context\":$serp_origination_context,\"serp_session_id\":$serp_session_id,\"turn_id\":$turn_id})",
                "edges",
                1
              ]
            }
          ]
        }
      },
      {
        "path": [
          "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_enabled,\"is_pagination_request\":$is_pagination_request,\"journey_session_id\":$journey_session_id,\"post_id\":$post_id,\"query\":$query,\"requested_unit_types\":$requested_unit_types,\"search_session_id\":$search_session_id,\"serp_origination_context\":$serp_origination_context,\"serp_session_id\":$serp_session_id,\"turn_id\":$turn_id})",
          "edges",
          2
        ],
        "label": "units",
        "data": {
          "__typename": "XDTTopSerpGraphQLConnectionEdge",
          "strong_id__": null,
          "node": {
            "__typename": "XDTTopSerpAccountsHCMUnit",
            "strong_id__": null,
            "is_fulfilled__(name:\"XDTTopSerpUnitInterface\")": true,
            "unit_type": "ACCOUNTS_HCM",
            "is_fulfilled__(name:\"XDTTopSerpAccountsHCMUnit\")": true,
            "rank_token": "1775669296269|6263b0f0a51af5839ec7294a2adef3a28c5b76d0a45cc94687aa702f404f8b78",
            "items": [
              {
                "__typename": "XDTUserDict",
                "strong_id__": "787132",
                "id": "787132",
                "is_fulfilled__(name:\"XDTUserDict\")": true,
                "fbid_v2": "17841400573960012",
                "username": "natgeo",
                "full_name": "National Geographic",
                "profile_pic_id": "3865702555259028436_787132",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/..."
              },
              {
                "__typename": "XDTUserDict",
                "strong_id__": "18091046",
                "id": "18091046",
                "is_fulfilled__(name:\"XDTUserDict\")": true,
                "fbid_v2": "17841401291380282",
                "username": "natgeotv",
                "full_name": "National Geographic TV",
                "profile_pic_id": "3865691934048399589_18091046",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/..."
              }
            ]
          },
          "cursor": null
        },
        "extensions": {
          "is_final": false,
          "fulfilled_payloads": [
            {
              "label": "TopSerpAccountsHCMFragment__force_flush",
              "path": [
                "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_enabled,\"is_pagination_request\":$is_pagination_request,\"journey_session_id\":$journey_session_id,\"post_id\":$post_id,\"query\":$query,\"requested_unit_types\":$requested_unit_types,\"search_session_id\":$search_session_id,\"serp_origination_context\":$serp_origination_context,\"serp_session_id\":$serp_session_id,\"turn_id\":$turn_id})",
                "edges",
                2
              ]
            }
          ]
        }
      }
    ]
  ]
}
```

</details>

---

### GET /gql/user/about

Get the "About this account" panel for a user: verified status,
country of registration, date the account was created, and the list
of former usernames. Returns user about info.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Id |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/about?id=787132"
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/about",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "787132"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/about?id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "username": "natgeo",
  "is_verified": true,
  "country": "United States",
  "date": "November 2010",
  "former_usernames": ""
}
```

</details>

---

### GET /gql/user/clips

Get user clips. Returns a list of Media objects (Reels).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `sort_by_views` | boolean | No | Sort By Views |
| `flat` | boolean | No | Flatten nested media objects into a single list |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/clips?user_id=787132"
    # Next page: add &max_id=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_clips_gql(user_id="787132")
    # Next page: cl.user_clips_gql(user_id="787132", max_id="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/clips",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "max_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/clips?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &max_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "stream_rows": [
    {
      "data": {
        "__typename": "Query",
        "strong_id__": null,
        "1$xdt_user_clips_graphql(data:$data)": {
          "is_fulfilled__(name:\"XDTGraphqlUserClipsResponse\")": true,
          "first_seen_media_id": null,
          "just_watched_context": null,
          "items": [
            {
              "media": {
                "__typename": "XDTMediaDict",
                "strong_id__": "3870025531093850440_1029649300",
                "id": "3870025531093850440_1029649300",
                "is_fulfilled__(name:\"XDTMediaDict\")": true,
                "clips_tab_pinned_user_ids": [],
                "clips_trial": null,
                "enable_media_notes_production": true,
                "inventory_source": null,
                "media_notes": {
                  "items": []
                },
                "floating_context_items": [],
                "media_overlay_info": null,
                "wearable_attribution_info": null,
                "image_versions2": {
                  "additional_candidates": {
                    "first_frame": {
                      "height": 1136,
                      "scans_profile": "e15",
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "width": 640
                    },
                    "igtv_first_frame": {
                      "width": 640,
                      "height": 1136,
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "scans_profile": "e15"
                    },
                    "smart_frame": null
                  },
                  "candidates": [
                    {
                      "height": 1333,
                      "scans_profile": "e35",
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "width": 750
                    }
                  ],
                  "smart_thumbnail_enabled": null,
                  "scrubber_spritesheet_info_candidates": {
                    "default": {
                      "1fvideo_length": 60.727,
                      "thumbnail_width": 100,
                      "thumbnail_height": 176,
                      "1fthumbnail_duration": 0.578352380952381,
                      "sprite_urls": [
                        "https://scontent-jnb2-1.cdninstagram.com/v/t51.71878-15/661377490_4446710915609804_6368747692439450584_n.jpg?_nc_ht=scontent-jnb2-1.cdninstagram.com&_nc_cat=108&_nc_oc=Q6cZ2gEdNZ8Rt4BXgIk_OIdIWnE_8QWMqY6776chA5BT6KCzAP_x9z1wa_dIiu9XcoxDYME&_nc_ohc=8YQN_m5Qfl0Q7kNvwESe46L&_nc_gid=hGipKzY9A3hyuapavqrJaQ&edm=AL8dhF4BAAAA&ccb=7-5&oh=00_Af02Inz7qsyu48TTmAoaAy5Wg52Hsp3gkJ4OTH5G7NOhqg&oe=69DC46C6&_nc_sid=dc74e4"
                      ],
                      "thumbnails_per_row": 15,
                      "total_thumbnail_num_per_sprite": 105,
                      "max_thumbnails_per_sprite": 105,
                      "sprite_width": 1500,
                      "sprite_height": 1232,
                      "rendered_width": 96,
                      "file_size_kb": 271
                    }
                  }
                },
                "media_type": 2,
                "original_height": 1920,
                "original_width": 1080,
                "pk": "3870025531093850440",
                "play_count": 2626281,
                "product_type": "clips",
                "video_versions": [
                  {
                    "height": 1280,
                    "id": "4284559321859069v",
                    "type": 101,
                    "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                    "width": 720
                  }
                ],
                "1fvideo_duration": 60.736000061035156,
                "meta_ai_content_deep_dive_prompt_v2": null,
                "meta_ai_contextual_voice_data": null,
                "crosspost_metadata": {
                  "fb_downstream_use_xpost_metadata": {
                    "downstream_use_xpost_deny_reason": "NONE"
                  }
                },
                "mv_link": null,
                "shimmed_mv_link": null
              }
            },
            {
              "media": {
                "__typename": "XDTMediaDict",
                "strong_id__": "3869494020385423326_787132",
                "id": "3869494020385423326_787132",
                "is_fulfilled__(name:\"XDTMediaDict\")": true,
                "clips_tab_pinned_user_ids": [],
                "clips_trial": null,
                "enable_media_notes_production": true,
                "inventory_source": null,
                "media_notes": {
                  "items": []
                },
                "floating_context_items": [],
                "media_overlay_info": null,
                "wearable_attribution_info": null,
                "image_versions2": {
                  "additional_candidates": {
                    "first_frame": {
                      "height": 1136,
                      "scans_profile": "e15",
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "width": 640
                    },
                    "igtv_first_frame": {
                      "width": 640,
                      "height": 1136,
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "scans_profile": "e15"
                    },
                    "smart_frame": null
                  },
                  "candidates": [
                    {
                      "height": 1333,
                      "scans_profile": "e35",
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "width": 750
                    }
                  ],
                  "smart_thumbnail_enabled": null,
                  "scrubber_spritesheet_info_candidates": {
                    "default": {
                      "1fvideo_length": 55.43,
                      "thumbnail_width": 100,
                      "thumbnail_height": 176,
                      "1fthumbnail_duration": 0.5279047619047619,
                      "sprite_urls": [
                        "https://scontent-jnb2-1.cdninstagram.com/v/t51.71878-15/660026027_948875084508987_6617144121092333726_n.jpg?_nc_ht=scontent-jnb2-1.cdninstagram.com&_nc_cat=103&_nc_oc=Q6cZ2gEdNZ8Rt4BXgIk_OIdIWnE_8QWMqY6776chA5BT6KCzAP_x9z1wa_dIiu9XcoxDYME&_nc_ohc=a82HNH3lYl8Q7kNvwGZuHLq&_nc_gid=hGipKzY9A3hyuapavqrJaQ&edm=AL8dhF4BAAAA&ccb=7-5&oh=00_Af0-HXlvB5U5H4RFOOnh6BnUnXsIrbfEdQf34VBzF8jSOg&oe=69DC6F24&_nc_sid=dc74e4"
                      ],
                      "thumbnails_per_row": 15,
                      "total_thumbnail_num_per_sprite": 105,
                      "max_thumbnails_per_sprite": 105,
                      "sprite_width": 1500,
                      "sprite_height": 1232,
                      "rendered_width": 96,
                      "file_size_kb": 276
                    }
                  }
                },
                "media_type": 2,
                "original_height": 1920,
                "original_width": 1080,
                "pk": "3869494020385423326",
                "play_count": 1496384,
                "product_type": "clips",
                "video_versions": [
                  {
                    "height": 1280,
                    "id": "2358585431274531v",
                    "type": 101,
                    "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                    "width": 720
                  }
                ],
                "1fvideo_duration": 55.44499969482422,
                "meta_ai_content_deep_dive_prompt_v2": null,
                "meta_ai_contextual_voice_data": null,
                "crosspost_metadata": {
                  "fb_downstream_use_xpost_metadata": {
                    "downstream_use_xpost_deny_reason": "NONE"
                  }
                },
                "mv_link": null,
                "shimmed_mv_link": null
              }
            },
            {
              "media": {
                "__typename": "XDTMediaDict",
                "strong_id__": "3868170261056492782_787132",
                "id": "3868170261056492782_787132",
                "is_fulfilled__(name:\"XDTMediaDict\")": true,
                "clips_tab_pinned_user_ids": [],
                "clips_trial": null,
                "enable_media_notes_production": true,
                "inventory_source": null,
                "media_notes": {
                  "items": []
                },
                "floating_context_items": [],
                "media_overlay_info": null,
                "wearable_attribution_info": null,
                "image_versions2": {
                  "additional_candidates": {
                    "first_frame": {
                      "height": 1136,
                      "scans_profile": "e15",
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "width": 640
                    },
                    "igtv_first_frame": {
                      "width": 640,
                      "height": 1136,
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "scans_profile": "e15"
                    },
                    "smart_frame": null
                  },
                  "candidates": [
                    {
                      "height": 1333,
                      "scans_profile": "e35",
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "width": 750
                    }
                  ],
                  "smart_thumbnail_enabled": null,
                  "scrubber_spritesheet_info_candidates": {
                    "default": {
                      "1fvideo_length": 47.881,
                      "thumbnail_width": 100,
                      "thumbnail_height": 176,
                      "1fthumbnail_duration": 0.4560095238095238,
                      "sprite_urls": [
                        "https://scontent-jnb2-1.cdninstagram.com/v/t51.71878-15/661407041_2382063302308753_1177647765954686603_n.jpg?_nc_ht=scontent-jnb2-1.cdninstagram.com&_nc_cat=101&_nc_oc=Q6cZ2gEdNZ8Rt4BXgIk_OIdIWnE_8QWMqY6776chA5BT6KCzAP_x9z1wa_dIiu9XcoxDYME&_nc_ohc=n5iQezOC2T8Q7kNvwHHli1Q&_nc_gid=hGipKzY9A3hyuapavqrJaQ&edm=AL8dhF4BAAAA&ccb=7-5&oh=00_Af04_bnNERIpWzKHbTZzudkajFjzIPsSSVvzI6EyDHHRqg&oe=69DC5D1E&_nc_sid=dc74e4"
                      ],
                      "thumbnails_per_row": 15,
                      "total_thumbnail_num_per_sprite": 105,
                      "max_thumbnails_per_sprite": 105,
                      "sprite_width": 1500,
                      "sprite_height": 1232,
                      "rendered_width": 96,
                      "file_size_kb": 274
                    }
                  }
                },
                "media_type": 2,
                "original_height": 1920,
                "original_width": 1080,
                "pk": "3868170261056492782",
                "play_count": 1307812,
                "product_type": "clips",
                "video_versions": [
                  {
                    "height": 1280,
                    "id": "799234956583164v",
                    "type": 101,
                    "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                    "width": 720
                  }
                ],
                "1fvideo_duration": 47.893001556396484,
                "meta_ai_content_deep_dive_prompt_v2": null,
                "meta_ai_contextual_voice_data": null,
                "crosspost_metadata": {
                  "fb_downstream_use_xpost_metadata": {
                    "downstream_use_xpost_deny_reason": "NONE"
                  }
                },
                "mv_link": null,
                "shimmed_mv_link": null
              }
            }
          ]
        }
      },
      "extensions": {
        "is_final": false,
        "server_metadata": {
          "request_start_time_ms": 1775669050005,
          "time_at_flush_ms": 1775669050307
        }
      },
      "status": "ok"
    },
    {
      "path": [
        "1$xdt_user_clips_graphql(data:$data)"
      ],
      "label": "ClipsProfilePagingInfo__force_flush",
      "data": {
        "is_fulfilled__(name:\"XDTGraphqlUserClipsResponse\")": true,
        "paging_info": {
          "max_id": "QVFEX2VqYVdpeWlJd3RRd1FHR2tjUjFnOTRjeWtxN3I3YkRXa21FRGtweTE0WHZmQnp5R21tdV9kVExYOXlIMVR3bFlqbzRuejdkeDZKYWRhOFdobFc5aw==",
          "more_available": true
        }
      },
      "extensions": {
        "is_final": false
      }
    },
    {
      "path": [
        "1$xdt_user_clips_graphql(data:$data)",
        "items",
        0
      ],
      "label": "ClipsViewerGraphQLFragment",
      "data": {
        "__typename": "XDTMediaDict",
        "strong_id__": "3870025531093850440_1029649300",
        "id": "3870025531093850440_1029649300",
        "is_fulfilled__(name:\"XDTMediaDict\")": true,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "wearable_attribution_info": null,
        "are_remixes_crosspostable": true,
        "crosspost_metadata": {
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "creator_viewer_insights": null,
        "attribution": null,
        "audience": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_by_sponsor": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "branded_content_ads_boost_post_tokens": null,
        "can_see_insights_as_brand": false,
        "can_view_more_preview_comments": false,
        "can_viewer_reshare": true,
        "can_viewer_save": true,
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "18064245098343903",
          "pk": "18064245098343903",
          "bit_flags": 0,
          "content_type": "comment",
          "1lcreated_at": 1775566807,
          "1lcreated_at_utc": 1775566807,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "3870025531093850440",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "Intruder alert! 🚨 Murder Hornets eat bees and their larvae, but these Asian honey bees aren't going to let their hive be destroyed without a fight. \n\n#SecretsOfTheBees is now streaming on @DisneyPlus and @hulu",
          "text_translation": null,
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "1029649300",
            "id": "1029649300",
            "is_fulfilled__(name:\"XDTUserDict\")": true,
            "pk": "1029649300",
            "username": "natgeoanimals",
            "full_name": "National Geographic Animals",
            "is_private": false,
            "1fcoeff_weight": null,
            "social_context": null,
            "is_active": null,
            "is_verified": true,
            "profile_pic_id": "3865698702530758137_1029649300",
            "profile_pic_url": "https://scontent-jnb2-1.cdninstagram.com/...",
            "has_onboarded_to_text_post_app": null,
            "follower_count": 15107879,
            "fbid_v2": "17841400519016088"
          },
          "user_id": "1029649300"
        },
        "caption_is_edited": false,
        "client_cache_key": "Mzg3MDAyNTUzMTA5Mzg1MDQ0MA==.3",
        "clips_attribution_info": null,
        "clips_tab_pinned_user_ids": [],
        "clips_trial": null,
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [
          {
            "__typename": "XDTUserDict",
            "strong_id__": "787132",
            "id": "787132",
            "full_name": "National Geographic",
            "has_onboarded_to_text_post_app": null,
            "is_private": false,
            "is_verified": true,
            "pk": "787132",
            "profile_pic_id": "3865702555259028436_787132",
            "profile_pic_url": "https://scontent-jnb2-1.cdninstagram.com/...",
            "username": "natgeo"
          }
        ],
        "code": "DW1F7dciplI",
        "comment_count": 499,
        "comment_inform_treatment": {
          "should_have_inform_treatment": false,
          "text": ""
        },
        "comment_likes_enabled": true,
        "comment_threading_enabled": true,
        "commenting_disabled_for_viewer": null,
        "comments_disabled": null,
        "commerciality_status": "not_commercial",
        "creative_config": null,
        "deleted_reason": 0,
        "1ldevice_timestamp": 177556301582,
        "dominant_color": null,
        "enable_media_notes_production": true,
        "inventory_source": null,
        "media_notes": {
          "items": []
        },
        "enable_waist": true,
        "explore_hide_comments": null,
        "facepile_top_likers": null,
        "fb_like_count": null,
        "fb_play_count": null,
        "filter_type": 0,
        "fundraiser_tag": {
          "beneficiary_name": null,
          "beneficiary_username": null,
          "can_viewer_donate": null,
          "can_viewer_remove_fundraiser_tag": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_owner_username": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "is_media_owner_fundraiser_owner": null,
          "progress_str": null,
          "show_fundraiser_owner_attribution": null,
          "thumbnail_display_url": null
        },
        "has_audio": true,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "has_liked": false,
        "has_more_comments": true,
        "has_reshares": null,
        "has_shared_to_fb": 0,
        "has_viewer_saved": null,
        "has_views_fetching": true,
        "hide_view_all_comment_entrypoint": true,
        "ig_media_sharing_disabled": false,
        "igtv_exists_in_viewer_series": null,
        "igtv_series_info": null,
        "igtv_shopping_info": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-jnb2-1.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-jnb2-1.cdninstagram.com/...",
              "width": 640
            }
          },
          "candidates": [
            {
              "height": 1333,
              "scans_profile": "e35",
              "url": "https://scontent-jnb2-1.cdninstagram.com/...",
              "width": 750
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 271,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_width": 1500,
              "1fthumbnail_duration": 0.578352381,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "1fvideo_length": 60.727
            }
          },
          "smart_thumbnail_enabled": null
        },
        "integrity_review_decision": "pending",
        "invited_coauthor_producers": [],
        "is_artist_pick": false,
        "is_comments_gif_composer_enabled": false,
        "is_currently_promoting_by_sponsor": null,
        "is_dash_eligible": 1,
        "is_fb_only": null,
        "is_in_profile_grid": false,
        "is_internal_only": null,
        "is_organic_product_tagging_eligible": true,
        "is_paid_partnership": false,
        "is_post_live": null,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_shared_from_basel": null,
        "is_third_party_downloads_eligible": false,
        "is_unified_video": false,
        "is_visual_reply_commenter_notice_enabled": true,
        "1flat": null,
        "like_and_view_counts_disabled": false,
        "share_count_disabled": false,
        "like_count": 51262,
        "1flng": null,
        "location": null,
        "logging_info_token": null,
        "mashup_info": null,
        "max_num_visible_preview_comments": 2,
        "media_appreciation_settings": null,
        "media_cropping_info": null,
        "media_notice": null,
        "media_overlay_info": null,
        "media_type": 2,
        "media_attributions_data": [],
        "music_metadata": null,
        "nearly_complete_copyright_match": null,
        "next_max_id": null,
        "number_of_qualities": 8,
        "organic_cta_info": null,
        "organic_cta_type": null,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiYTAzNjc4YTY4MzY1NGI4Nzg2MzgwY2Y2NjA3OTJkZWMzODcwMDI1NTMxMDkzODUwNDQwIiwic2VydmVyX3Rva2VuIjoiMTc3NTY2OTA1MDMyM3wzODcwMDI1NTMxMDkzODUwNDQwfDMxOTYwMDgzOTU5fGVhNTI3NGY2NjRlN2Y3OGQ0YWJlNzFiMTJjMzNhYWI0NzhmZjNjZjMyOTY4MTFjNGQ5OTBjODY4Njg2MzA4YzgifSwic2lnbmF0dXJlIjoiIn0=",
        "original_height": 1920,
        "original_media_has_visual_reply_media": false,
        "original_width": 1080,
        "photo_of_you": false,
        "play_count": 2626281,
        "preview": null,
        "product_tags": null,
        "profile_grid_control_enabled": false,
        "reshare_count": 11654,
        "senders": [],
        "sharing_friction_info": {
          "should_have_sharing_friction": false
        },
        "shop_routing_user_id": null,
        "should_request_ads": false,
        "floating_context_items": [],
        "social_context": [],
        "sponsor_tags": null,
        "story_notify_me_stickers": null,
        "story_polls": null,
        "story_prompts": null,
        "story_sliders": null,
        "subscribe_cta_visible": false,
        "subscription_media_visibility": null,
        "1ltaken_at": 1775566804,
        "thumbnails": null,
        "title": null,
        "upcoming_event": null,
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "1029649300",
          "id": "1029649300",
          "is_fulfilled__(name:\"XDTUserDict\")": true,
          "pk": "1029649300",
          "username": "natgeoanimals",
          "full_name": "National Geographic Animals",
          "is_private": false,
          "1fcoeff_weight": null,
          "social_context": null,
          "is_active": null,
          "is_verified": true,
          "profile_pic_id": "3865698702530758137_1029649300",
          "profile_pic_url": "https://scontent-jnb2-1.cdninstagram.com/...",
          "has_onboarded_to_text_post_app": null,
          "follower_count": 15107879,
          "fbid_v2": "17841400519016088"
        },
        "usertags": null,
        "video_codec": "av01.0.04M.08.0.111.01.01.01.0",
        "1fvideo_subtitles_confidence": null,
        "video_subtitles_enabled": null,
        "video_subtitles_status": null,
        "video_subtitles_uri": null,
        "video_subtitles_locale": null,
        "byoa_langs": null,
        "translated_video_subtitles": null,
        "video_sticker_locales": [],
        "sticker_translations_enabled": null,
        "clips_karaoke_caption": null,
        "clips_captions": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "view_count": null,
        "view_state_item_type": 128,
        "visual_comment_reply_sticker_info": null,
        "visual_replies_info": null,
        "xpost_deny_reason": null,
        "top_likers": []
      },
      "extensions": {
        "is_final": false
      }
    }
  ]
}
```

</details>

---

### GET /gql/user/followers/chunk

⚠️ Billing: 2 requests per call. Returns a list of User objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/followers/chunk?user_id=787132"
    # Next page: add &end_cursor=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_followers_chunk_gql(user_id="787132")
    # Next page: cl.user_followers_chunk_gql(user_id="787132", end_cursor="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/followers/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "end_cursor": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/followers/chunk?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &end_cursor=... to URL
    ```

<details>
<summary>Example response</summary>

```json
[
  [
    {
      "pk": "39306753607",
      "id": "39306753607",
      "username": "mollahnathan",
      "full_name": "Nathan Mollah",
      "profile_pic_url": "https://scontent-lax3-2.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false,
      "reel": {
        "id": 39306753607,
        "expiring_at": 1775755446,
        "has_pride_media": false,
        "latest_reel_media": 0,
        "owner": {
          "id": 39306753607,
          "profile_pic_url": "https://scontent-lax3-2.cdninstagram.com/...",
          "username": "mollahnathan"
        }
      }
    },
    {
      "pk": "79702408816",
      "id": "79702408816",
      "username": "ilsrtr",
      "full_name": "李 聖 靈 統 領",
      "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false,
      "reel": {
        "id": 79702408816,
        "expiring_at": 1775755446,
        "has_pride_media": false,
        "latest_reel_media": 1775643912,
        "owner": {
          "id": 79702408816,
          "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
          "username": "ilsrtr"
        }
      }
    },
    {
      "pk": "32456705511",
      "id": "32456705511",
      "username": "was_wildanimalssurvival",
      "full_name": "Wild Animals Survival",
      "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false,
      "reel": {
        "id": 32456705511,
        "expiring_at": 1775755446,
        "has_pride_media": false,
        "latest_reel_media": 0,
        "owner": {
          "id": 32456705511,
          "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
          "username": "was_wildanimalssurvival"
        }
      }
    }
  ],
  "QVFDVHduT05fM3B5SnIyNko4X3VHRVBSMXdURU9vaWEtVm5OVFB4OGszMEpZcVpOaTB5N1RRSU9haVozOTFpNURoeEhXN1hOVHkyRlFsZldnYmcybVEtQg=="
]
```

</details>

---

### GET /gql/user/following/chunk

⚠️ Billing: 2 requests per call. Returns a list of User objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/following/chunk?user_id=787132"
    # Next page: add &end_cursor=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_following_chunk_gql(user_id="787132")
    # Next page: cl.user_following_chunk_gql(user_id="787132", end_cursor="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/following/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "end_cursor": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/following/chunk?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &end_cursor=... to URL
    ```

<details>
<summary>Example response</summary>

```json
[
  [
    {
      "pk": "68012770661",
      "id": "68012770661",
      "username": "natgeofamily",
      "full_name": "National Geographic Family",
      "profile_pic_url": "https://scontent-lga3-1.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false
    },
    {
      "pk": "20650647",
      "id": "20650647",
      "username": "russwest44",
      "full_name": "Russell Westbrook",
      "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
      "is_private": false,
      "is_verified": true
    },
    {
      "pk": "3956077735",
      "id": "3956077735",
      "username": "borgeousland",
      "full_name": "Børge Ousland",
      "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
      "is_private": false,
      "is_verified": true
    }
  ],
  "QVFCWGNtMTAzWDZLY3lvRk8wSFdDX3VTcDRrbDhmV3lCcXBaZGVaekU1azZ6SG9WWmZyaUJRZzNKb2MzcmJObm5TdzNJRjhoN2FOS3R3WEFRVjluZ2Zzcg=="
]
```

</details>

---

### GET /gql/user/highlights

Web alternative to /v2/user/highlights with its own raw envelope and cursor.

Highlights: `response.data.highlights.edges[].node`. Pass `next_page_id` as
`page_id`. Tray nodes have no `created_at`, `media_count`,
`is_pinned_highlight`. Serving-viewer data is omitted. Returns a list of Highlight objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `page_id` | string | No | Use next_page_id from the previous response. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `count` | integer | No | Requested page size; Instagram may return a different size |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/highlights?user_id=25025320"
    # Next page: add &page_id=... from previous response
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/highlights",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "25025320"},
    )
    # Next page: add "page_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/highlights?user_id=25025320",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "response": {
    "data": {
      "highlights": {
        "edges": [
          {
            "node": {
              "id": "highlight:18223279177302854",
              "title": "close friends",
              "cover_media": {
                "cropped_image_version": {
                  "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/756700225_1653985762331725_8429300849500507026_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ccb=7-5&_nc_sid=acbce5&_nc_ohc=y9B4jqUTvEkQ7kNvwEBgJVM&_nc_oc=AdqcOLq9Iw84APRwKveAynayd9Nq54U0_hsucD6qJ_xGo_mdiaN6pxQW6Py-D8BmJsQ&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=RBI4i1r0F6haVghgtmDZbQ&_nc_ss=706a8&oh=00_AQO17PGe5T3ZpuJHB70q-rHnh8nPF1R6x3WGNdEHkK1rWw&oe=6ADBB4BE"
                }
              },
              "user": {
                "username": "instagram",
                "id": "25025320"
              },
              "__typename": "XDTReelDict"
            },
            "cursor": ""
          },
          {
            "node": {
              "id": "highlight:18612622252018257",
              "title": "🎤🎶🎸",
              "cover_media": {
                "cropped_image_version": {
                  "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/755867844_1751720619182762_5430881549273743299_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ccb=7-5&_nc_sid=acbce5&_nc_ohc=gyjlB1gMi7oQ7kNvwFHWE3W&_nc_oc=Adpf-KvTuWUpFEPEJFDgQ-_QwMeRNurzBfLYPgPHFt92H7PnTf8-GUMhYLmF0ysVhJo&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=RBI4i1r0F6haVghgtmDZbQ&_nc_ss=706a8&oh=00_AQNflGtXY1qBJsDTGEQaTZlosTs-7aHNXag3wPSC4vxmAA&oe=6ADBB8EF"
                }
              },
              "user": {
                "username": "instagram",
                "id": "25025320"
              },
              "__typename": "XDTReelDict"
            },
            "cursor": ""
          },
          {
            "node": {
              "id": "highlight:18029499352961095",
              "title": "what’s new",
              "cover_media": {
                "cropped_image_version": {
                  "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/755331856_1609699020573638_4426177467586352650_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ccb=7-5&_nc_sid=acbce5&_nc_ohc=vCxJClyO6J8Q7kNvwHAi8bZ&_nc_oc=Adpgx2HSWgTeik6tPsTtuS-7XRAR8PP6-Zx0kG7uul6uAkcATqKPtKlNWKbwi-V0H5g&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=RBI4i1r0F6haVghgtmDZbQ&_nc_ss=706a8&oh=00_AQNp4XEW2Sy4pnc53omjODGObw_fPlQV0jFSjTxaFdeDNg&oe=6ADBE573"
                }
              },
              "user": {
                "username": "instagram",
                "id": "25025320"
              },
              "__typename": "XDTReelDict"
            },
            "cursor": ""
          }
        ],
        "page_info": {
          "end_cursor": null,
          "has_next_page": false,
          "has_previous_page": false,
          "start_cursor": null
        }
      }
    },
    "extensions": {
      "server_metadata": {
        "request_start_time_ms": 1792408768983,
        "time_at_flush_ms": 1792408769285
      },
      "is_final": true
    }
  },
  "next_page_id": null
}
```

</details>

---

### GET /gql/user/medias

Get user medias. Returns a list of Media objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `profile_grid_items_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `flat` | boolean | No | Flatten nested media objects into a single list |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/medias?user_id=787132"
    # Next page: add &profile_grid_items_cursor=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_medias_gql(user_id="787132")
    # Next page: cl.user_medias_gql(user_id="787132", profile_grid_items_cursor="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/medias",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "profile_grid_items_cursor": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/medias?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &profile_grid_items_cursor=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "stream_rows": [
    {
      "data": {
        "__typename": "Query",
        "strong_id__": null,
        "1$xdt_api__v1__profile_timeline(_request_data:{\"count\":$count,\"exclude_comment\":$exclude_comment,\"fetch_all_highlights\":$fetch_all_highlights,\"fetch_media_for_highlights\":$include_associated_highlights,\"fetch_profile_grid_items\":$fetch_profile_grid_items,\"is_pull_to_refresh\":$is_pull_to_refresh,\"max_id\":$max_id,\"pinned_profile_grid_items_ids\":$pinned_profile_grid_items_ids,\"profile_grid_items_cursor\":$profile_grid_items_cursor},user_id:$user_id)": {
          "is_fulfilled__(name:\"XDTProfileFeedDict\")": true,
          "__typename": "XDTProfileFeedDict",
          "strong_id__": null,
          "is_fulfilled__(name:\"XDTHintableResponse\")": true,
          "client_hints": {
            "is_fulfilled__(name:\"XDTClientHints\")": true,
            "version": 4,
            "media": [
              {
                "is_fulfilled__(name:\"XDTMediaHint\")": true,
                "resources": [
                  {
                    "is_fulfilled__(name:\"XDTMediaResourceHint\")": true,
                    "image": {
                      "is_fulfilled__(name:\"XDTImageCandidate\")": true,
                      "width": 750,
                      "height": 1333,
                      "url": "https://scontent-lga3-3.cdninstagram.com/...",
                      "scans_profile": "e35"
                    }
                  }
                ]
              },
              {
                "is_fulfilled__(name:\"XDTMediaHint\")": true,
                "resources": [
                  {
                    "is_fulfilled__(name:\"XDTMediaResourceHint\")": true,
                    "image": {
                      "is_fulfilled__(name:\"XDTImageCandidate\")": true,
                      "width": 750,
                      "height": 1333,
                      "url": "https://scontent-lga3-3.cdninstagram.com/...",
                      "scans_profile": "e35"
                    }
                  }
                ]
              },
              {
                "is_fulfilled__(name:\"XDTMediaHint\")": true,
                "resources": [
                  {
                    "is_fulfilled__(name:\"XDTMediaResourceHint\")": true,
                    "image": {
                      "is_fulfilled__(name:\"XDTImageCandidate\")": true,
                      "width": 750,
                      "height": 500,
                      "url": "https://scontent-lga3-2.cdninstagram.com/...",
                      "scans_profile": "e35"
                    }
                  }
                ]
              }
            ]
          }
        }
      },
      "extensions": {
        "is_final": false,
        "fulfilled_payloads": [
          {
            "label": "ClientHintsResponse__force_flush",
            "path": [
              "1$xdt_api__v1__profile_timeline(_request_data:{\"count\":$count,\"exclude_comment\":$exclude_comment,\"fetch_all_highlights\":$fetch_all_highlights,\"fetch_media_for_highlights\":$include_associated_highlights,\"fetch_profile_grid_items\":$fetch_profile_grid_items,\"is_pull_to_refresh\":$is_pull_to_refresh,\"max_id\":$max_id,\"pinned_profile_grid_items_ids\":$pinned_profile_grid_items_ids,\"profile_grid_items_cursor\":$profile_grid_items_cursor},user_id:$user_id)"
            ]
          }
        ],
        "server_metadata": {
          "request_start_time_ms": 1775669043059,
          "time_at_flush_ms": 1775669043410
        }
      },
      "status": "ok"
    },
    {
      "path": [
        "1$xdt_api__v1__profile_timeline(_request_data:{\"count\":$count,\"exclude_comment\":$exclude_comment,\"fetch_all_highlights\":$fetch_all_highlights,\"fetch_media_for_highlights\":$include_associated_highlights,\"fetch_profile_grid_items\":$fetch_profile_grid_items,\"is_pull_to_refresh\":$is_pull_to_refresh,\"max_id\":$max_id,\"pinned_profile_grid_items_ids\":$pinned_profile_grid_items_ids,\"profile_grid_items_cursor\":$profile_grid_items_cursor},user_id:$user_id)"
      ],
      "label": "ProfileTimelineFragment__force_flush",
      "data": {
        "is_fulfilled__(name:\"XDTProfileFeedDict\")": true,
        "pinned_profile_grid_items_ids": "",
        "profile_grid_items_cursor": "QVFCckZvU1EzbFRPY19MRE1rSklVM0ptelB1eERGa3lvOWJuaFN3ZkUxdVBSS3RWenpjbXFGM0V6bnRNWEl5cnpoOF9iWEI1dTFzOW03bGRYUE5lQTdGQQ==",
        "profile_grid_items": [
          {
            "__typename": "XDTProfileGridItemDict",
            "strong_id__": null,
            "is_fulfilled__(name:\"XDTProfileGridItemDict\")": true,
            "highlight": null,
            "item_type": "media",
            "media": {
              "__typename": "XDTMediaDict",
              "strong_id__": "3865659729796199935_787132",
              "id": "3865659729796199935_787132",
              "is_fulfilled__(name:\"XDTMediaDict\")": true,
              "carousel_media_count": null,
              "carousel_media": null,
              "content_views_count": null,
              "enable_waist": true,
              "image_versions2": {
                "additional_candidates": {
                  "first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lga3-3.cdninstagram.com/...",
                    "width": 640
                  },
                  "igtv_first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lga3-3.cdninstagram.com/...",
                    "width": 640
                  },
                  "smart_frame": null
                },
                "candidates": [
                  {
                    "estimated_scans_sizes": [
                      24827,
                      49654,
                      74482
                    ],
                    "height": 1333,
                    "scans_profile": "e35",
                    "url": "https://scontent-lga3-3.cdninstagram.com/...",
                    "width": 750
                  }
                ],
                "scrubber_spritesheet_info_candidates": {
                  "default": {
                    "file_size_kb": 264,
                    "max_thumbnails_per_sprite": 105,
                    "rendered_width": 96,
                    "sprite_height": 1232,
                    "sprite_width": 1500,
                    "1fthumbnail_duration": 0.5723904762,
                    "thumbnail_height": 176,
                    "thumbnail_width": 100,
                    "thumbnails_per_row": 15,
                    "total_thumbnail_num_per_sprite": 105,
                    "1fvideo_length": 60.101
                  }
                },
                "smart_thumbnail_enabled": null
              },
              "media_cropping_info": null,
              "media_type": 2,
              "original_height": 1280,
              "original_width": 720,
              "pk": "3865659729796199935",
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "product_type": "clips",
              "timeline_pinned_user_ids": [
                "787132"
              ],
              "open_carousel_submission_state": null,
              "all_previous_submitters": null,
              "user": {
                "__typename": "XDTUserDict",
                "strong_id__": "787132",
                "id": "787132",
                "account_type": 2,
                "all_media_count": null,
                "allowed_commenter_type": null,
                "can_boost_post": null,
                "can_see_organic_insights": null,
                "fan_club_info": {
                  "autosave_to_exclusive_highlight": null,
                  "connected_member_count": null,
                  "fan_club_id": null,
                  "fan_club_name": null,
                  "fan_consideration_page_revamp_eligiblity": null,
                  "has_enough_subscribers_for_ssc": null,
                  "is_fan_club_referral_eligible": null,
                  "is_fan_club_gifting_eligible": null,
                  "subscriber_count": null
                },
                "fbid_v2": "17841400573960012",
                "feed_post_reshare_disabled": false,
                "full_name": "National Geographic",
                "has_anonymous_profile_picture": false,
                "has_onboarded_to_text_post_app": null,
                "interop_messaging_user_fbid": "113671860027320",
                "is_active_on_text_post_app": true,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "liked_clips_count": null,
                "pk": "787132",
                "profile_pic_id": "3865702555259028436_787132",
                "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
                "reel_auto_archive": null,
                "show_account_transparency_details": true,
                "show_insights_terms": null,
                "third_party_downloads_enabled": 2,
                "transparency_product_enabled": false,
                "username": "natgeo"
              },
              "1ltaken_at": 1775048403
            }
          },
          {
            "__typename": "XDTProfileGridItemDict",
            "strong_id__": null,
            "is_fulfilled__(name:\"XDTProfileGridItemDict\")": true,
            "highlight": null,
            "item_type": "media",
            "media": {
              "__typename": "XDTMediaDict",
              "strong_id__": "3844732796656436386_787132",
              "id": "3844732796656436386_787132",
              "is_fulfilled__(name:\"XDTMediaDict\")": true,
              "carousel_media_count": null,
              "carousel_media": null,
              "content_views_count": null,
              "enable_waist": true,
              "image_versions2": {
                "additional_candidates": {
                  "first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lga3-3.cdninstagram.com/...",
                    "width": 640
                  },
                  "igtv_first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lga3-3.cdninstagram.com/...",
                    "width": 640
                  },
                  "smart_frame": null
                },
                "candidates": [
                  {
                    "estimated_scans_sizes": [
                      48270,
                      96540,
                      144811
                    ],
                    "height": 1333,
                    "scans_profile": "e35",
                    "url": "https://scontent-lga3-3.cdninstagram.com/...",
                    "width": 750
                  }
                ],
                "scrubber_spritesheet_info_candidates": {
                  "default": {
                    "file_size_kb": 313,
                    "max_thumbnails_per_sprite": 105,
                    "rendered_width": 96,
                    "sprite_height": 1232,
                    "sprite_width": 1500,
                    "1fthumbnail_duration": 0.5721333333,
                    "thumbnail_height": 176,
                    "thumbnail_width": 100,
                    "thumbnails_per_row": 15,
                    "total_thumbnail_num_per_sprite": 105,
                    "1fvideo_length": 60.074
                  }
                },
                "smart_thumbnail_enabled": null
              },
              "media_cropping_info": null,
              "media_type": 2,
              "original_height": 1280,
              "original_width": 720,
              "pk": "3844732796656436386",
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "product_type": "clips",
              "timeline_pinned_user_ids": [
                "787132"
              ],
              "open_carousel_submission_state": null,
              "all_previous_submitters": null,
              "user": {
                "__typename": "XDTUserDict",
                "strong_id__": "787132",
                "id": "787132",
                "account_type": 2,
                "all_media_count": null,
                "allowed_commenter_type": null,
                "can_boost_post": null,
                "can_see_organic_insights": null,
                "fan_club_info": {
                  "autosave_to_exclusive_highlight": null,
                  "connected_member_count": null,
                  "fan_club_id": null,
                  "fan_club_name": null,
                  "fan_consideration_page_revamp_eligiblity": null,
                  "has_enough_subscribers_for_ssc": null,
                  "is_fan_club_referral_eligible": null,
                  "is_fan_club_gifting_eligible": null,
                  "subscriber_count": null
                },
                "fbid_v2": "17841400573960012",
                "feed_post_reshare_disabled": false,
                "full_name": "National Geographic",
                "has_anonymous_profile_picture": false,
                "has_onboarded_to_text_post_app": null,
                "interop_messaging_user_fbid": "113671860027320",
                "is_active_on_text_post_app": true,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "liked_clips_count": null,
                "pk": "787132",
                "profile_pic_id": "3865702555259028436_787132",
                "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
                "reel_auto_archive": null,
                "show_account_transparency_details": true,
                "show_insights_terms": null,
                "third_party_downloads_enabled": 2,
                "transparency_product_enabled": false,
                "username": "natgeo"
              },
              "1ltaken_at": 1772550004
            }
          },
          {
            "__typename": "XDTProfileGridItemDict",
            "strong_id__": null,
            "is_fulfilled__(name:\"XDTProfileGridItemDict\")": true,
            "highlight": null,
            "item_type": "media",
            "media": {
              "__typename": "XDTMediaDict",
              "strong_id__": "3870670793969876810_787132",
              "id": "3870670793969876810_787132",
              "is_fulfilled__(name:\"XDTMediaDict\")": true,
              "carousel_media_count": 10,
              "carousel_media": [
                {
                  "__typename": "XDTMediaDict",
                  "strong_id__": "3870670683399590370_787132",
                  "id": "3870670683399590370_787132",
                  "carousel_parent_id": "3870670793969876810_787132",
                  "image_versions2": {
                    "candidates": [
                      {
                        "width": 1439,
                        "height": 959,
                        "url": "https://scontent-lga3-2.cdninstagram.com/...",
                        "scans_profile": "e35",
                        "estimated_scans_sizes": [
                          56778,
                          113556,
                          170335
                        ]
                      },
                      {
                        "width": 750,
                        "height": 500,
                        "url": "https://scontent-lga3-2.cdninstagram.com/...",
                        "scans_profile": "e35",
                        "estimated_scans_sizes": [
                          27979,
                          55958,
                          83938
                        ]
                      }
                    ],
                    "smart_thumbnail_enabled": null
                  },
                  "is_dash_eligible": null,
                  "media_type": 1,
                  "original_width": 1439,
                  "original_height": 959,
                  "pk": "3870670683399590370"
                },
                {
                  "__typename": "XDTMediaDict",
                  "strong_id__": "3870670679968669302_787132",
                  "id": "3870670679968669302_787132",
                  "carousel_parent_id": "3870670793969876810_787132",
                  "image_versions2": {
                    "candidates": [
                      {
                        "width": 1439,
                        "height": 959,
                        "url": "https://scontent-lga3-2.cdninstagram.com/...",
                        "scans_profile": "e35",
                        "estimated_scans_sizes": [
                          40239,
                          80479,
                          120719
                        ]
                      },
                      {
                        "width": 750,
                        "height": 500,
                        "url": "https://scontent-lga3-2.cdninstagram.com/...",
                        "scans_profile": "e35",
                        "estimated_scans_sizes": [
                          19829,
                          39659,
                          59488
                        ]
                      }
                    ],
                    "smart_thumbnail_enabled": null
                  },
                  "is_dash_eligible": null,
                  "media_type": 1,
                  "original_width": 1439,
                  "original_height": 959,
                  "pk": "3870670679968669302"
                },
                {
                  "__typename": "XDTMediaDict",
                  "strong_id__": "3870670694816531730_787132",
                  "id": "3870670694816531730_787132",
                  "carousel_parent_id": "3870670793969876810_787132",
                  "image_versions2": {
                    "candidates": [
                      {
                        "width": 1440,
                        "height": 1080,
                        "url": "https://scontent-lga3-2.cdninstagram.com/...",
                        "scans_profile": "e35",
                        "estimated_scans_sizes": [
                          51971,
                          103943,
                          155915
                        ]
                      },
                      {
                        "width": 750,
                        "height": 563,
                        "url": "https://scontent-lga3-2.cdninstagram.com/...",
                        "scans_profile": "e35",
                        "estimated_scans_sizes": [
                          25599,
                          51198,
                          76797
                        ]
                      }
                    ],
                    "smart_thumbnail_enabled": null
                  },
                  "is_dash_eligible": null,
                  "media_type": 1,
                  "original_width": 1440,
                  "original_height": 1080,
                  "pk": "3870670694816531730"
                }
              ],
              "content_views_count": null,
              "enable_waist": true,
              "image_versions2": {
                "additional_candidates": null,
                "candidates": [
                  {
                    "estimated_scans_sizes": [
                      56778,
                      113556,
                      170335
                    ],
                    "height": 959,
                    "scans_profile": "e35",
                    "url": "https://scontent-lga3-2.cdninstagram.com/...",
                    "width": 1439
                  },
                  {
                    "estimated_scans_sizes": [
                      27979,
                      55958,
                      83938
                    ],
                    "height": 500,
                    "scans_profile": "e35",
                    "url": "https://scontent-lga3-2.cdninstagram.com/...",
                    "width": 750
                  }
                ],
                "scrubber_spritesheet_info_candidates": null,
                "smart_thumbnail_enabled": null
              },
              "media_cropping_info": null,
              "media_type": 8,
              "original_height": 959,
              "original_width": 1439,
              "pk": "3870670793969876810",
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "product_type": "carousel_container",
              "timeline_pinned_user_ids": [],
              "open_carousel_submission_state": "closed",
              "all_previous_submitters": [],
              "user": {
                "__typename": "XDTUserDict",
                "strong_id__": "787132",
                "id": "787132",
                "account_type": 2,
                "all_media_count": null,
                "allowed_commenter_type": null,
                "can_boost_post": null,
                "can_see_organic_insights": null,
                "fan_club_info": {
                  "autosave_to_exclusive_highlight": null,
                  "connected_member_count": null,
                  "fan_club_id": null,
                  "fan_club_name": null,
                  "fan_consideration_page_revamp_eligiblity": null,
                  "has_enough_subscribers_for_ssc": null,
                  "is_fan_club_referral_eligible": null,
                  "is_fan_club_gifting_eligible": null,
                  "subscriber_count": null
                },
                "fbid_v2": "17841400573960012",
                "feed_post_reshare_disabled": false,
                "full_name": "National Geographic",
                "has_anonymous_profile_picture": false,
                "has_onboarded_to_text_post_app": null,
                "interop_messaging_user_fbid": "113671860027320",
                "is_active_on_text_post_app": true,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "liked_clips_count": null,
                "pk": "787132",
                "profile_pic_id": "3865702555259028436_787132",
                "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
                "reel_auto_archive": null,
                "show_account_transparency_details": true,
                "show_insights_terms": null,
                "third_party_downloads_enabled": 2,
                "transparency_product_enabled": false,
                "username": "natgeo"
              },
              "1ltaken_at": 1775642401
            }
          }
        ],
        "more_available": true,
        "next_max_id": "3868170261056492782",
        "num_results": 12,
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "full_name": "National Geographic",
          "has_onboarded_to_text_post_app": null,
          "is_cannes": false,
          "is_private": false,
          "is_verified": true,
          "pk": "787132",
          "profile_grid_display_type": "default",
          "profile_overlay_info": {
            "bloks_payload": null,
            "overlay_format": "NONE"
          },
          "profile_pic_id": "3865702555259028436_787132",
          "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
          "username": "natgeo",
          "user_activation_info": {
            "activation_type": null
          }
        },
        "auto_load_more_enabled": true
      },
      "extensions": {
        "is_final": false
      }
    },
    {
      "path": [
        "1$xdt_api__v1__profile_timeline(_request_data:{\"count\":$count,\"exclude_comment\":$exclude_comment,\"fetch_all_highlights\":$fetch_all_highlights,\"fetch_media_for_highlights\":$include_associated_highlights,\"fetch_profile_grid_items\":$fetch_profile_grid_items,\"is_pull_to_refresh\":$is_pull_to_refresh,\"max_id\":$max_id,\"pinned_profile_grid_items_ids\":$pinned_profile_grid_items_ids,\"profile_grid_items_cursor\":$profile_grid_items_cursor},user_id:$user_id)",
        "profile_grid_items",
        11
      ],
      "label": "ProfileTimelineMediaItemDeferredFields",
      "data": {
        "__typename": "XDTMediaDict",
        "strong_id__": "3868170261056492782_787132",
        "id": "3868170261056492782_787132",
        "is_fulfilled__(name:\"XDTMediaDict\")": true,
        "linked_media_data": null,
        "channel_tag_data": null,
        "organic_cta_type": null,
        "organic_cta_info": null,
        "story_prompts": null,
        "carousel_media_pending_post_count": null,
        "main_feed_carousel_starting_media_id": null,
        "1ftallest_media_aspect_ratio": null,
        "open_to_public_submission_description_text": null,
        "is_dismiss_pending_media_banner": null,
        "save_count": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiNTdjODYyYTBkNzEzNDhhNjk0YzVkYzhhN2QxZWEzMzIzODY4MTcwMjYxMDU2NDkyNzgyIiwic2VydmVyX3Rva2VuIjoiMTc3NTY2OTA0MzgyM3wzODY4MTcwMjYxMDU2NDkyNzgyfDM0MTY1NDk1NTU5fDE3NmMwMzc0ZDNhZWFkZGQwOWJlYWQxZjNiZDU5NzQ2NThhNTVlOGI1Mjg5NDRiNzhkNDhmMzYyZjBlMWQzMWUifSwic2lnbmF0dXJlIjoiIn0=",
        "wearable_attribution_info": null,
        "accessibility_caption": null,
        "are_remixes_crosspostable": true,
        "crosspost": null,
        "crosspost_metadata": {
          "fb_crosspost_deeplink_profile_id": null,
          "fb_crosspost_fbid": null,
          "is_feedback_aggregated": null,
          "th_unified_feedback_row_tap_target_url": null,
          "unified_feedback_enabled": null,
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "attribution_content_url": null,
        "audience": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "original_media_has_visual_reply_media": false,
        "like_and_view_counts_disabled": false,
        "share_count_disabled": false,
        "code": "DWugFulAJTu",
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [
          {
            "__typename": "XDTUserDict",
            "strong_id__": "271370325",
            "id": "271370325",
            "full_name": "christine wilkinson, phd",
            "is_private": false,
            "is_verified": false,
            "profile_pic_id": "3245086179333885169_271370325",
            "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
            "username": "christine_eleanor",
            "user_activation_info": {
              "activation_type": null
            }
          }
        ],
        "invited_coauthor_producers": [],
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "18083194658064008",
          "pk": "18083194658064008",
          "bit_flags": 0,
          "content_type": "comment",
          "1lcreated_at": 1775404813,
          "1lcreated_at_utc": 1775404813,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "has_translation": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "3868170261056492782",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "Spotted hyenas are a powerful example of the resilience and strength found in nature. For wildlife ecologist, conservation scientist, and National Geographic Explorer Dr. Christine Wilkinson (@christine_eleanor), these reminders are what wonder is all about. \n\n#StepIntoWonder with National Geographic’s #EarthMonth collection on @DisneyPlus.",
          "text_translation": null,
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "787132",
            "id": "787132",
            "username": "natgeo",
            "full_name": "National Geographic",
            "is_private": false,
            "1fcoeff_weight": null,
            "social_context": null,
            "is_active": null,
            "is_verified": true,
            "profile_pic_id": "3865702555259028436_787132",
            "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
            "has_onboarded_to_text_post_app": null,
            "follower_count": 274988953,
            "fbid_v2": "17841400573960012"
          }
        },
        "caption_add_on": null,
        "caption_is_edited": false,
        "carousel_last_edited_at": null,
        "creator_viewer_insights": null,
        "community_notes_info": {
          "has_viewer_submitted_note": false,
          "note_submission_disabled": false,
          "enable_submission_friction": false,
          "is_eligible_for_request_a_note": true
        },
        "can_modify_carousel": null,
        "can_viewer_save": true,
        "can_viewer_reshare": true,
        "has_liked": false,
        "top_likers": [],
        "facepile_top_likers": null,
        "floating_context_items": [],
        "social_context": [],
        "is_comments_gif_composer_enabled": false,
        "is_currently_promoting_by_sponsor": null,
        "is_auto_created": null,
        "is_cutout_sticker_allowed": false,
        "is_eligible_for_media_note_recs_nux": null,
        "is_reuse_allowed": false,
        "is_post_live_clips_media": false,
        "is_quiet_post": false,
        "is_shared_from_basel": null,
        "media_attributions_data": [],
        "igbio_product": null,
        "location": null,
        "play_count": 1307812,
        "like_count": 7490,
        "client_cache_key": "Mzg2ODE3MDI2MTA1NjQ5Mjc4Mg==.3",
        "filter_type": 0,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "subscribe_cta_visible": false,
        "video_subtitles_locale": null,
        "translated_video_subtitles": null,
        "byoa_langs": null,
        "video_sticker_locales": [],
        "sticker_translations_enabled": null,
        "clips_karaoke_caption": null,
        "clips_captions": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "should_request_ads": false,
        "is_paid_partnership": false,
        "sponsor_tags": null,
        "is_visual_reply_commenter_notice_enabled": true,
        "clips_tab_pinned_user_ids": [],
        "is_in_profile_grid": false,
        "profile_grid_control_enabled": false,
        "owner": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "can_see_quiet_post_attribution": true,
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "profile_pic_id": "3865702555259028436_787132",
          "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
          "show_account_transparency_details": true,
          "transparency_product_enabled": false,
          "username": "natgeo"
        },
        "fundraiser_tag": {
          "beneficiary_username": null,
          "beneficiary_name": null,
          "can_viewer_donate": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "has_standalone_fundraiser": false,
          "progress_str": null,
          "thumbnail_display_url": null,
          "is_media_owner_fundraiser_owner": null,
          "fundraiser_owner_username": null,
          "show_fundraiser_owner_attribution": null,
          "can_viewer_remove_fundraiser_tag": null
        },
        "comment_likes_enabled": true,
        "comments_disabled": null,
        "comment_threading_enabled": true,
        "creative_config": null,
        "max_num_visible_preview_comments": 2,
        "has_more_comments": true,
        "has_tagged_users": true,
        "fb_user_tags": {
          "in": []
        },
        "has_reshares": null,
        "preview": null,
        "product_collection_tag": null,
        "product_suggestions": null,
        "product_tags": null,
        "photo_of_you": false,
        "is_organic_product_tagging_eligible": true,
        "media_notice": null,
        "media_overlay_info": null,
        "boost_upsell_banner_payload": null,
        "is_fb_only": null,
        "is_artist_pick": false,
        "can_see_insights_as_brand": false,
        "comment_count": 78,
        "comment_inform_treatment": {
          "action_type": null,
          "should_have_inform_treatment": false,
          "text": "",
          "url": null
        },
        "can_view_more_preview_comments": false,
        "hide_view_all_comment_entrypoint": true,
        "inline_composer_display_condition": null,
        "1finline_composer_imp_trigger_time": null,
        "is_third_party_downloads_eligible": false,
        "ig_media_sharing_disabled": false,
        "has_viewer_saved": null,
        "carousel_media": null,
        "number_of_qualities": 7,
        "is_dash_eligible": 1,
        "upcoming_event": null,
        "usertags": null,
        "video_codec": "vp09.00.31.08.00.01.01.01.00",
        "video_versions": [
          {
            "url": "https://scontent-lga3-1.cdninstagram.com/...",
            "type": 101,
            "width": 720,
            "height": 1280
          }
        ],
        "1fvideo_duration": 47.8930015564,
        "1fvideo_subtitles_confidence": null,
        "video_subtitles_enabled": null,
        "video_subtitles_status": null,
        "video_subtitles_uri": null,
        "visibility": null,
        "view_count": null,
        "visual_comment_reply_sticker_info": null,
        "visual_replies_info": null,
        "xpost_deny_reason": null,
        "xpost_deny_reason_enum": null,
        "threads_xpost_deny_reason": null,
        "has_audio": true,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "reshare_count": 154,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_post_live": null,
        "deleted_reason": 0,
        "has_shared_to_fb": 0,
        "dominant_color": null,
        "music_metadata": null,
        "fb_comment_count": null,
        "fb_like_count": null,
        "fb_play_count": null,
        "ig_play_count": 1307812,
        "autodub_status": null,
        "mashup_info": null,
        "enable_media_notes_production": true,
        "media_repost_count": 91,
        "media_reposter_bottomsheet_enabled": false,
        "media_notes": {
          "items": []
        },
        "clips_attribution_info": null,
        "mv_link": null,
        "shimmed_mv_link": null
      },
      "extensions": {
        "is_final": false
      }
    }
  ]
}
```

</details>

---

### GET /gql/user/reposts

Get user media reposts

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |
| `repost_next_max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `flat` | boolean | No | Flatten nested response into simple items list |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/reposts?user_id=787132"
    # Next page: add &repost_next_max_id=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_reposts_gql(user_id="787132")
    # Next page: cl.user_reposts_gql(user_id="787132", repost_next_max_id="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/reposts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    # Next page: add "repost_next_max_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/reposts?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &repost_next_max_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "__typename": "Query",
    "strong_id__": null,
    "1$fetch__XDTUserDict(id:$id)": {
      "__typename": "XDTUserDict",
      "strong_id__": "787132",
      "id": "787132",
      "username": "natgeo",
      "1$user_reposts_timeline(max_id:$max_id)": {
        "is_fulfilled__(name:\"XDTProfileFeedDict\")": true,
        "repost_grid_items": [
          {
            "item_type": "media",
            "media": {
              "__typename": "XDTMediaDict",
              "strong_id__": "3870843069143258083_30018101",
              "id": "3870843069143258083_30018101",
              "is_fulfilled__(name:\"XDTMediaDict\")": true,
              "all_previous_submitters": null,
              "carousel_media": null,
              "carousel_media_count": null,
              "carousel_media_pending_post_count": null,
              "channel_tag_data": null,
              "content_views_count": null,
              "enable_media_notes_production": true,
              "enable_waist": true,
              "facepile_top_likers": null,
              "gen_ai_detection_method": {
                "detection_method": "NONE"
              },
              "has_delayed_metadata": false,
              "image_versions2": {
                "additional_candidates": {
                  "first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax7-1.cdninstagram.com/...",
                    "width": 640
                  },
                  "igtv_first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax7-1.cdninstagram.com/...",
                    "width": 640
                  },
                  "smart_frame": null
                },
                "candidates": [
                  {
                    "estimated_scans_sizes": [
                      7834,
                      15669,
                      23504
                    ],
                    "height": 1280,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax3-2.cdninstagram.com/...",
                    "width": 720
                  }
                ],
                "scrubber_spritesheet_info_candidates": {
                  "default": {
                    "file_size_kb": 504,
                    "max_thumbnails_per_sprite": 105,
                    "rendered_width": 96,
                    "sprite_height": 1232,
                    "sprite_width": 1500,
                    "1fthumbnail_duration": 1.4113333333333333,
                    "thumbnail_height": 176,
                    "thumbnail_width": 100,
                    "thumbnails_per_row": 15,
                    "total_thumbnail_num_per_sprite": 105,
                    "1fvideo_length": 148.19
                  }
                },
                "smart_thumbnail_enabled": null
              },
              "is_dismiss_pending_media_banner": null,
              "main_feed_carousel_starting_media_id": null,
              "media_cropping_info": {
                "four_by_three_crop": {
                  "1fcrop_bottom": 0.842105263157894,
                  "1fcrop_left": 0.0,
                  "1fcrop_right": 1.0,
                  "1fcrop_top": 0.092426187419768
                },
                "square_crop": null
              },
              "media_notes": {
                "is_fulfilled__(name:\"XDTMediaNotesResponse\")": true,
                "items": [
                  {
                    "audience": 7,
                    "1lcreated_at": 1775668091,
                    "has_translation": false,
                    "id": "18067580990658315",
                    "note_response_info": null,
                    "note_style": 13,
                    "reactions": [],
                    "text": "",
                    "user": {
                      "__typename": "XDTUserDict",
                      "strong_id__": "787132",
                      "id": "787132",
                      "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                      "username": "natgeo"
                    },
                    "user_id": "787132"
                  }
                ]
              },
              "media_repost_count": 1,
              "media_reposter_bottomsheet_enabled": false,
              "media_type": 2,
              "open_carousel_submission_state": null,
              "open_to_public_submission_description_text": null,
              "organic_cta_info": null,
              "organic_cta_type": null,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiZGE4MGE2NDlhNGU1NGMzNGEzYmY0YWMyMzUwMjBhNDMzODcwODQzMDY5MTQzMjU4MDgzIiwic2VydmVyX3Rva2VuIjoiMTc3NTY2OTA0NzgyM3wzODcwODQzMDY5MTQzMjU4MDgzfDMyNjk0NjI2NjQ2fDI0YTUxMjAwN2U0NDk5M2M5ZTA1NDk2MTQyNDU1YjQ5ODg4ZWU2Yzc4MzVjYjg0NzIzMGViZDU2MWUzN2MyMzgifSwic2lnbmF0dXJlIjoiIn0=",
              "original_height": 1920,
              "original_width": 1080,
              "pk": "3870843069143258083",
              "product_type": "clips",
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "save_count": null,
              "story_prompts": null,
              "1ltaken_at": 1775660746,
              "1ftallest_media_aspect_ratio": null,
              "timeline_pinned_user_ids": [],
              "user": {
                "__typename": "XDTUserDict",
                "strong_id__": "30018101",
                "id": "30018101",
                "account_type": 2,
                "all_media_count": null,
                "allowed_commenter_type": null,
                "can_boost_post": null,
                "can_see_organic_insights": null,
                "fan_club_info": {
                  "autosave_to_exclusive_highlight": null,
                  "connected_member_count": null,
                  "fan_club_id": null,
                  "fan_club_name": null,
                  "fan_consideration_page_revamp_eligiblity": null,
                  "has_enough_subscribers_for_ssc": null,
                  "is_fan_club_gifting_eligible": null,
                  "is_fan_club_referral_eligible": null,
                  "subscriber_count": null
                },
                "fbid_v2": "17841400063030469",
                "feed_post_reshare_disabled": false,
                "full_name": "Hollywood Records",
                "has_anonymous_profile_picture": false,
                "has_onboarded_to_text_post_app": null,
                "interop_messaging_user_fbid": "102264417840763",
                "is_active_on_text_post_app": true,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "liked_clips_count": null,
                "pk": "30018101",
                "profile_pic_id": "3801355028326713704_30018101",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                "reel_auto_archive": null,
                "show_account_transparency_details": true,
                "show_insights_terms": null,
                "third_party_downloads_enabled": 1,
                "transparency_product_enabled": false,
                "username": "hollywoodrecords"
              },
              "wearable_attribution_info": null,
              "accessibility_caption": null,
              "are_remixes_crosspostable": true,
              "attribution_content_url": null,
              "audience": null,
              "autodub_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "boost_upsell_banner_payload": null,
              "boosted_post_id": null,
              "boosted_status": null,
              "byoa_langs": null,
              "can_modify_carousel": null,
              "can_see_insights_as_brand": false,
              "can_view_more_preview_comments": false,
              "can_viewer_reshare": true,
              "can_viewer_save": true,
              "caption": {
                "__typename": "XDTCommentDict",
                "strong_id__": "18067566809658315",
                "pk": "18067566809658315",
                "bit_flags": 0,
                "content_type": "comment",
                "1lcreated_at": 1775660697,
                "1lcreated_at_utc": 1775660697,
                "did_report_as_spam": false,
                "has_translation": null,
                "is_covered": false,
                "is_ranked_comment": false,
                "media_id": "3870843069143258083",
                "private_reply_status": 0,
                "share_enabled": false,
                "status": "Active",
                "text": "We are all one, vibrating together. 🙏🍃 @maejor dives into the inspiration behind @natgeo’s Earth Moods: Frequencies, Vol. 1 from Maejor, featuring five instrumental songs built around therapeutic frequencies and global soundscapes. This #EarthMonth, find calm, support your focus and well-being...listen now wherever you stream music.\n\n#StepIntoWonder with Earth Moods and the full #EarthMonth collection from National Geographic, now streaming on @disneyplus.",
                "type": 1,
                "user": {
                  "__typename": "XDTUserDict",
                  "strong_id__": "30018101",
                  "id": "30018101",
                  "1fcoeff_weight": null,
                  "fbid_v2": "17841400063030469",
                  "follower_count": 306651,
                  "full_name": "Hollywood Records",
                  "has_onboarded_to_text_post_app": null,
                  "is_active": null,
                  "is_private": false,
                  "is_verified": true,
                  "pk": "30018101",
                  "profile_pic_id": "3801355028326713704_30018101",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "social_context": null,
                  "username": "hollywoodrecords"
                }
              },
              "caption_add_on": null,
              "caption_is_edited": false,
              "carousel_last_edited_at": null,
              "client_cache_key": "Mzg3MDg0MzA2OTE0MzI1ODA4Mw==.3",
              "clips_attribution_info": null,
              "clips_karaoke_caption": null,
              "clips_captions": null,
              "clips_captions_translations_urls": null,
              "clips_tab_pinned_user_ids": [],
              "clips_text": null,
              "coauthor_producer_can_see_organic_insights": false,
              "coauthor_producers": [
                {
                  "__typename": "XDTUserDict",
                  "strong_id__": "18091046",
                  "id": "18091046",
                  "full_name": "National Geographic TV",
                  "is_private": false,
                  "is_verified": true,
                  "pk": "18091046",
                  "profile_pic_id": "3865691934048399589_18091046",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "username": "natgeotv"
                }
              ],
              "code": "DW3_0NFkRPj",
              "comment_count": 0,
              "comment_inform_treatment": {
                "action_type": null,
                "should_have_inform_treatment": false,
                "text": "",
                "url": null
              },
              "comment_likes_enabled": true,
              "comment_threading_enabled": true,
              "comments_disabled": null,
              "community_notes_info": {
                "enable_submission_friction": false,
                "has_viewer_submitted_note": false,
                "note_submission_disabled": false
              },
              "creative_config": null,
              "creator_viewer_insights": null,
              "crosspost": null,
              "crosspost_metadata": {
                "fb_crosspost_deeplink_profile_id": null,
                "fb_crosspost_fbid": null,
                "fb_downstream_use_xpost_metadata": {
                  "downstream_use_xpost_deny_reason": "NONE"
                },
                "is_feedback_aggregated": null,
                "th_unified_feedback_row_tap_target_url": null,
                "unified_feedback_enabled": null
              },
              "deleted_reason": 0,
              "dominant_color": null,
              "fb_comment_count": null,
              "fb_like_count": null,
              "fb_play_count": null,
              "filter_type": 0,
              "fundraiser_tag": {
                "beneficiary_name": null,
                "beneficiary_username": null,
                "can_viewer_donate": null,
                "can_viewer_remove_fundraiser_tag": null,
                "contextual_title_str": null,
                "formatted_amount_raised": null,
                "formatted_fundraiser_progress_info_text": null,
                "formatted_goal_amount": null,
                "fundraiser_id": null,
                "fundraiser_owner_username": null,
                "fundraiser_title": null,
                "fundraiser_type": null,
                "has_standalone_fundraiser": false,
                "is_media_owner_fundraiser_owner": null,
                "progress_str": null,
                "show_fundraiser_owner_attribution": null,
                "thumbnail_display_url": null
              },
              "has_audio": true,
              "has_hidden_comments": null,
              "has_liked": false,
              "has_more_comments": false,
              "has_reshares": null,
              "has_shared_to_fb": 0,
              "has_tagged_users": true,
              "has_viewer_saved": null,
              "hide_view_all_comment_entrypoint": true,
              "ig_media_sharing_disabled": false,
              "ig_play_count": 3228,
              "igbio_product": null,
              "inline_composer_display_condition": null,
              "1finline_composer_imp_trigger_time": null,
              "invited_coauthor_producers": [],
              "is_artist_pick": false,
              "is_auto_created": null,
              "is_comments_gif_composer_enabled": true,
              "is_currently_promoting_by_sponsor": null,
              "is_cutout_sticker_allowed": false,
              "is_dash_eligible": 1,
              "is_eligible_for_media_note_recs_nux": null,
              "is_fb_only": null,
              "is_in_profile_grid": false,
              "is_organic_product_tagging_eligible": true,
              "is_paid_partnership": false,
              "is_post_live": null,
              "is_post_live_clips_media": false,
              "is_quiet_post": false,
              "is_reshare_of_text_post_app_media_in_ig": false,
              "is_reuse_allowed": false,
              "is_shared_from_basel": null,
              "is_third_party_downloads_eligible": true,
              "is_visual_reply_commenter_notice_enabled": true,
              "like_and_view_counts_disabled": false,
              "like_count": 51,
              "media_attributions_data": [],
              "location": null,
              "mashup_info": null,
              "max_num_visible_preview_comments": 2,
              "media_notice": null,
              "media_overlay_info": null,
              "music_metadata": null,
              "mv_link": null,
              "number_of_qualities": 4,
              "original_media_has_visual_reply_media": false,
              "owner": {
                "__typename": "XDTUserDict",
                "strong_id__": "30018101",
                "id": "30018101",
                "can_see_quiet_post_attribution": true,
                "fbid_v2": "17841400063030469",
                "feed_post_reshare_disabled": false,
                "full_name": "Hollywood Records",
                "has_anonymous_profile_picture": false,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "pk": "30018101",
                "profile_pic_id": "3801355028326713704_30018101",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                "show_account_transparency_details": true,
                "transparency_product_enabled": false,
                "username": "hollywoodrecords"
              },
              "photo_of_you": false,
              "play_count": 3228,
              "preview": null,
              "product_collection_tag": null,
              "product_suggestions": null,
              "product_tags": null,
              "profile_grid_control_enabled": false,
              "reshare_count": 0,
              "share_count_disabled": false,
              "shimmed_mv_link": null,
              "should_request_ads": false,
              "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
              "social_context": [],
              "sticker_translations_enabled": null,
              "subscribe_cta_visible": false,
              "threads_xpost_deny_reason": null,
              "top_likers": [],
              "translated_video_subtitles": null,
              "upcoming_event": null,
              "usertags": null,
              "video_codec": "vp09.00.21.08.00.01.01.01.00",
              "1fvideo_duration": 148.20799255371094,
              "video_sticker_locales": [],
              "1fvideo_subtitles_confidence": null,
              "video_subtitles_enabled": null,
              "video_subtitles_locale": null,
              "video_subtitles_status": null,
              "video_subtitles_uri": null,
              "video_versions": [
                {
                  "height": 1280,
                  "id": "1430983184998566v",
                  "type": 101,
                  "url": "https://scontent-lax3-1.cdninstagram.com/...",
                  "width": 720
                }
              ],
              "view_count": null,
              "visibility": null,
              "visual_comment_reply_sticker_info": null,
              "visual_replies_info": null,
              "xpost_deny_reason": null,
              "xpost_deny_reason_enum": null,
              "floating_context_items": []
            }
          },
          {
            "item_type": "media",
            "media": {
              "__typename": "XDTMediaDict",
              "strong_id__": "3870130142916282392_18091046",
              "id": "3870130142916282392_18091046",
              "is_fulfilled__(name:\"XDTMediaDict\")": true,
              "all_previous_submitters": null,
              "carousel_media": null,
              "carousel_media_count": null,
              "carousel_media_pending_post_count": null,
              "channel_tag_data": null,
              "content_views_count": null,
              "enable_media_notes_production": true,
              "enable_waist": true,
              "facepile_top_likers": null,
              "gen_ai_detection_method": {
                "detection_method": "NONE"
              },
              "has_delayed_metadata": false,
              "image_versions2": {
                "additional_candidates": {
                  "first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax7-1.cdninstagram.com/...",
                    "width": 640
                  },
                  "igtv_first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax7-1.cdninstagram.com/...",
                    "width": 640
                  },
                  "smart_frame": null
                },
                "candidates": [
                  {
                    "estimated_scans_sizes": [
                      22800,
                      45600,
                      68400
                    ],
                    "height": 1333,
                    "scans_profile": "e35",
                    "url": "https://scontent-lax3-1.cdninstagram.com/...",
                    "width": 750
                  }
                ],
                "scrubber_spritesheet_info_candidates": {
                  "default": {
                    "file_size_kb": 368,
                    "max_thumbnails_per_sprite": 105,
                    "rendered_width": 96,
                    "sprite_height": 1232,
                    "sprite_width": 1500,
                    "1fthumbnail_duration": 0.4081809523809524,
                    "thumbnail_height": 176,
                    "thumbnail_width": 100,
                    "thumbnails_per_row": 15,
                    "total_thumbnail_num_per_sprite": 105,
                    "1fvideo_length": 42.859
                  }
                },
                "smart_thumbnail_enabled": null
              },
              "is_dismiss_pending_media_banner": null,
              "main_feed_carousel_starting_media_id": null,
              "media_cropping_info": null,
              "media_notes": {
                "is_fulfilled__(name:\"XDTMediaNotesResponse\")": true,
                "items": [
                  {
                    "audience": 7,
                    "1lcreated_at": 1775577889,
                    "has_translation": false,
                    "id": "17948733029984622",
                    "note_response_info": null,
                    "note_style": 13,
                    "reactions": [],
                    "text": "",
                    "user": {
                      "__typename": "XDTUserDict",
                      "strong_id__": "787132",
                      "id": "787132",
                      "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                      "username": "natgeo"
                    },
                    "user_id": "787132"
                  }
                ]
              },
              "media_repost_count": 33,
              "media_reposter_bottomsheet_enabled": false,
              "media_type": 2,
              "open_carousel_submission_state": null,
              "open_to_public_submission_description_text": null,
              "organic_cta_info": null,
              "organic_cta_type": null,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiZGE4MGE2NDlhNGU1NGMzNGEzYmY0YWMyMzUwMjBhNDMzODcwMTMwMTQyOTE2MjgyMzkyIiwic2VydmVyX3Rva2VuIjoiMTc3NTY2OTA0NzgzOXwzODcwMTMwMTQyOTE2MjgyMzkyfDMyNjk0NjI2NjQ2fGMyYzMyNDM5OWExOGMxZmE1MGE3YTU1OWEzOTIzZjEzZTU3NTFmY2Q4YzNmMTIzZDk1NzZmMDhlMTdmOWI0N2YifSwic2lnbmF0dXJlIjoiIn0=",
              "original_height": 1920,
              "original_width": 1080,
              "pk": "3870130142916282392",
              "product_type": "clips",
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "save_count": null,
              "story_prompts": null,
              "1ltaken_at": 1775577621,
              "1ftallest_media_aspect_ratio": null,
              "timeline_pinned_user_ids": [],
              "user": {
                "__typename": "XDTUserDict",
                "strong_id__": "18091046",
                "id": "18091046",
                "account_type": 2,
                "all_media_count": null,
                "allowed_commenter_type": null,
                "can_boost_post": null,
                "can_see_organic_insights": null,
                "fan_club_info": {
                  "autosave_to_exclusive_highlight": null,
                  "connected_member_count": null,
                  "fan_club_id": null,
                  "fan_club_name": null,
                  "fan_consideration_page_revamp_eligiblity": null,
                  "has_enough_subscribers_for_ssc": null,
                  "is_fan_club_gifting_eligible": null,
                  "is_fan_club_referral_eligible": null,
                  "subscriber_count": null
                },
                "fbid_v2": "17841401291380282",
                "feed_post_reshare_disabled": false,
                "full_name": "National Geographic TV",
                "has_anonymous_profile_picture": false,
                "has_onboarded_to_text_post_app": null,
                "interop_messaging_user_fbid": "105432187515418",
                "is_active_on_text_post_app": true,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "liked_clips_count": null,
                "pk": "18091046",
                "profile_pic_id": "3865691934048399589_18091046",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                "reel_auto_archive": null,
                "show_account_transparency_details": true,
                "show_insights_terms": null,
                "third_party_downloads_enabled": 2,
                "transparency_product_enabled": false,
                "username": "natgeotv"
              },
              "wearable_attribution_info": null,
              "accessibility_caption": null,
              "are_remixes_crosspostable": true,
              "attribution_content_url": null,
              "audience": null,
              "autodub_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "boost_upsell_banner_payload": null,
              "boosted_post_id": null,
              "boosted_status": null,
              "byoa_langs": null,
              "can_modify_carousel": null,
              "can_see_insights_as_brand": false,
              "can_view_more_preview_comments": false,
              "can_viewer_reshare": true,
              "can_viewer_save": true,
              "caption": {
                "__typename": "XDTCommentDict",
                "strong_id__": "17948732129984622",
                "pk": "17948732129984622",
                "bit_flags": 0,
                "content_type": "comment",
                "1lcreated_at": 1775577607,
                "1lcreated_at_utc": 1775577607,
                "did_report_as_spam": false,
                "has_translation": null,
                "is_covered": false,
                "is_ranked_comment": false,
                "media_id": "3870130142916282392",
                "private_reply_status": 0,
                "share_enabled": false,
                "status": "Active",
                "text": "Moments of wonder don't just come from nature—but from those who understand it masterfully too. That was conservationist and National Geographic Explorer @drsteveboyes' experience when searching for Angola's mythical \"ghost elephants\" with Xui, a San master tracker. \n\n#StepIntoWonder with National Geographic’s #EarthMonth collection and stream #GhostElephants on @DisneyPlus.",
                "type": 1,
                "user": {
                  "__typename": "XDTUserDict",
                  "strong_id__": "18091046",
                  "id": "18091046",
                  "1fcoeff_weight": null,
                  "fbid_v2": "17841401291380282",
                  "follower_count": 7301283,
                  "full_name": "National Geographic TV",
                  "has_onboarded_to_text_post_app": null,
                  "is_active": null,
                  "is_private": false,
                  "is_verified": true,
                  "pk": "18091046",
                  "profile_pic_id": "3865691934048399589_18091046",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "social_context": null,
                  "username": "natgeotv"
                }
              },
              "caption_add_on": null,
              "caption_is_edited": false,
              "carousel_last_edited_at": null,
              "client_cache_key": "Mzg3MDEzMDE0MjkxNjI4MjM5Mg==.3",
              "clips_attribution_info": null,
              "clips_karaoke_caption": null,
              "clips_captions": null,
              "clips_captions_translations_urls": null,
              "clips_tab_pinned_user_ids": [],
              "clips_text": null,
              "coauthor_producer_can_see_organic_insights": false,
              "coauthor_producers": [
                {
                  "__typename": "XDTUserDict",
                  "strong_id__": "1260571151",
                  "id": "1260571151",
                  "full_name": "Steve Boyes",
                  "is_private": false,
                  "is_verified": true,
                  "pk": "1260571151",
                  "profile_pic_id": "3019168329369961544_1260571151",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "username": "drsteveboyes"
                },
                {
                  "__typename": "XDTUserDict",
                  "strong_id__": "15473083628",
                  "id": "15473083628",
                  "full_name": "Nat Geo Documentary Films",
                  "is_private": false,
                  "is_verified": true,
                  "pk": "15473083628",
                  "profile_pic_id": "3865721697802787660_15473083628",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "username": "natgeodocs"
                }
              ],
              "code": "DW1dtwzDogY",
              "comment_count": 26,
              "comment_inform_treatment": {
                "action_type": null,
                "should_have_inform_treatment": false,
                "text": "",
                "url": null
              },
              "comment_likes_enabled": true,
              "comment_threading_enabled": true,
              "comments_disabled": null,
              "community_notes_info": {
                "enable_submission_friction": false,
                "has_viewer_submitted_note": false,
                "note_submission_disabled": false
              },
              "creative_config": null,
              "creator_viewer_insights": null,
              "crosspost": null,
              "crosspost_metadata": {
                "fb_crosspost_deeplink_profile_id": null,
                "fb_crosspost_fbid": null,
                "fb_downstream_use_xpost_metadata": {
                  "downstream_use_xpost_deny_reason": "NONE"
                },
                "is_feedback_aggregated": null,
                "th_unified_feedback_row_tap_target_url": null,
                "unified_feedback_enabled": null
              },
              "deleted_reason": 0,
              "dominant_color": null,
              "fb_comment_count": null,
              "fb_like_count": null,
              "fb_play_count": null,
              "filter_type": 0,
              "fundraiser_tag": {
                "beneficiary_name": null,
                "beneficiary_username": null,
                "can_viewer_donate": null,
                "can_viewer_remove_fundraiser_tag": null,
                "contextual_title_str": null,
                "formatted_amount_raised": null,
                "formatted_fundraiser_progress_info_text": null,
                "formatted_goal_amount": null,
                "fundraiser_id": null,
                "fundraiser_owner_username": null,
                "fundraiser_title": null,
                "fundraiser_type": null,
                "has_standalone_fundraiser": false,
                "is_media_owner_fundraiser_owner": null,
                "progress_str": null,
                "show_fundraiser_owner_attribution": null,
                "thumbnail_display_url": null
              },
              "has_audio": true,
              "has_hidden_comments": null,
              "has_liked": false,
              "has_more_comments": true,
              "has_reshares": null,
              "has_shared_to_fb": 0,
              "has_tagged_users": true,
              "has_viewer_saved": null,
              "hide_view_all_comment_entrypoint": true,
              "ig_media_sharing_disabled": false,
              "ig_play_count": 93699,
              "igbio_product": null,
              "inline_composer_display_condition": null,
              "1finline_composer_imp_trigger_time": null,
              "invited_coauthor_producers": [],
              "is_artist_pick": false,
              "is_auto_created": null,
              "is_comments_gif_composer_enabled": false,
              "is_currently_promoting_by_sponsor": null,
              "is_cutout_sticker_allowed": false,
              "is_dash_eligible": 1,
              "is_eligible_for_media_note_recs_nux": null,
              "is_fb_only": null,
              "is_in_profile_grid": false,
              "is_organic_product_tagging_eligible": true,
              "is_paid_partnership": false,
              "is_post_live": null,
              "is_post_live_clips_media": false,
              "is_quiet_post": false,
              "is_reshare_of_text_post_app_media_in_ig": false,
              "is_reuse_allowed": false,
              "is_shared_from_basel": null,
              "is_third_party_downloads_eligible": false,
              "is_visual_reply_commenter_notice_enabled": true,
              "like_and_view_counts_disabled": false,
              "like_count": 2510,
              "media_attributions_data": [],
              "location": null,
              "mashup_info": null,
              "max_num_visible_preview_comments": 2,
              "media_notice": null,
              "media_overlay_info": null,
              "music_metadata": null,
              "mv_link": null,
              "number_of_qualities": 8,
              "original_media_has_visual_reply_media": false,
              "owner": {
                "__typename": "XDTUserDict",
                "strong_id__": "18091046",
                "id": "18091046",
                "can_see_quiet_post_attribution": true,
                "fbid_v2": "17841401291380282",
                "feed_post_reshare_disabled": false,
                "full_name": "National Geographic TV",
                "has_anonymous_profile_picture": false,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "pk": "18091046",
                "profile_pic_id": "3865691934048399589_18091046",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                "show_account_transparency_details": true,
                "transparency_product_enabled": false,
                "username": "natgeotv"
              },
              "photo_of_you": false,
              "play_count": 93699,
              "preview": null,
              "product_collection_tag": null,
              "product_suggestions": null,
              "product_tags": null,
              "profile_grid_control_enabled": false,
              "reshare_count": 35,
              "share_count_disabled": false,
              "shimmed_mv_link": null,
              "should_request_ads": false,
              "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
              "social_context": [],
              "sticker_translations_enabled": null,
              "subscribe_cta_visible": false,
              "threads_xpost_deny_reason": null,
              "top_likers": [],
              "translated_video_subtitles": null,
              "upcoming_event": null,
              "usertags": null,
              "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
              "1fvideo_duration": 42.858001708984375,
              "video_sticker_locales": [],
              "1fvideo_subtitles_confidence": null,
              "video_subtitles_enabled": null,
              "video_subtitles_locale": null,
              "video_subtitles_status": null,
              "video_subtitles_uri": null,
              "video_versions": [
                {
                  "height": 1280,
                  "id": "1291971733040522v",
                  "type": 101,
                  "url": "https://scontent-lax3-2.cdninstagram.com/...",
                  "width": 720
                }
              ],
              "view_count": null,
              "visibility": null,
              "visual_comment_reply_sticker_info": null,
              "visual_replies_info": null,
              "xpost_deny_reason": null,
              "xpost_deny_reason_enum": null,
              "floating_context_items": []
            }
          },
          {
            "item_type": "media",
            "media": {
              "__typename": "XDTMediaDict",
              "strong_id__": "3869523223822719896_18091046",
              "id": "3869523223822719896_18091046",
              "is_fulfilled__(name:\"XDTMediaDict\")": true,
              "all_previous_submitters": null,
              "carousel_media": null,
              "carousel_media_count": null,
              "carousel_media_pending_post_count": null,
              "channel_tag_data": null,
              "content_views_count": null,
              "enable_media_notes_production": true,
              "enable_waist": true,
              "facepile_top_likers": null,
              "gen_ai_detection_method": {
                "detection_method": "NONE"
              },
              "has_delayed_metadata": false,
              "image_versions2": {
                "additional_candidates": {
                  "first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax3-1.cdninstagram.com/...",
                    "width": 640
                  },
                  "igtv_first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax3-1.cdninstagram.com/...",
                    "width": 640
                  },
                  "smart_frame": null
                },
                "candidates": [
                  {
                    "estimated_scans_sizes": [
                      18719,
                      37438,
                      56158
                    ],
                    "height": 1333,
                    "scans_profile": "e35",
                    "url": "https://scontent-lax7-1.cdninstagram.com/...",
                    "width": 750
                  }
                ],
                "scrubber_spritesheet_info_candidates": {
                  "default": {
                    "file_size_kb": 315,
                    "max_thumbnails_per_sprite": 105,
                    "rendered_width": 96,
                    "sprite_height": 1232,
                    "sprite_width": 1500,
                    "1fthumbnail_duration": 0.7265142857142858,
                    "thumbnail_height": 176,
                    "thumbnail_width": 100,
                    "thumbnails_per_row": 15,
                    "total_thumbnail_num_per_sprite": 105,
                    "1fvideo_length": 76.284
                  }
                },
                "smart_thumbnail_enabled": null
              },
              "is_dismiss_pending_media_banner": null,
              "main_feed_carousel_starting_media_id": null,
              "media_cropping_info": null,
              "media_notes": {
                "is_fulfilled__(name:\"XDTMediaNotesResponse\")": true,
                "items": [
                  {
                    "audience": 7,
                    "1lcreated_at": 1775510140,
                    "has_translation": false,
                    "id": "17924460174101740",
                    "note_response_info": null,
                    "note_style": 13,
                    "reactions": [],
                    "text": "",
                    "user": {
                      "__typename": "XDTUserDict",
                      "strong_id__": "787132",
                      "id": "787132",
                      "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                      "username": "natgeo"
                    },
                    "user_id": "787132"
                  }
                ]
              },
              "media_repost_count": 203,
              "media_reposter_bottomsheet_enabled": false,
              "media_type": 2,
              "open_carousel_submission_state": null,
              "open_to_public_submission_description_text": null,
              "organic_cta_info": null,
              "organic_cta_type": null,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiZGE4MGE2NDlhNGU1NGMzNGEzYmY0YWMyMzUwMjBhNDMzODY5NTIzMjIzODIyNzE5ODk2Iiwic2VydmVyX3Rva2VuIjoiMTc3NTY2OTA0NzgzOXwzODY5NTIzMjIzODIyNzE5ODk2fDMyNjk0NjI2NjQ2fDIyNzIxZjZkMDA1NmI1ZWQ4ZWRhZGEzOWU4ZTZlOTYzNjQ0ZGRkMDRiNjIyY2Q1ZmM4Njk2ZjZiN2I5MDI3NTMifSwic2lnbmF0dXJlIjoiIn0=",
              "original_height": 1920,
              "original_width": 1080,
              "pk": "3869523223822719896",
              "product_type": "clips",
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "save_count": null,
              "story_prompts": null,
              "1ltaken_at": 1775509220,
              "1ftallest_media_aspect_ratio": null,
              "timeline_pinned_user_ids": [],
              "user": {
                "__typename": "XDTUserDict",
                "strong_id__": "18091046",
                "id": "18091046",
                "account_type": 2,
                "all_media_count": null,
                "allowed_commenter_type": null,
                "can_boost_post": null,
                "can_see_organic_insights": null,
                "fan_club_info": {
                  "autosave_to_exclusive_highlight": null,
                  "connected_member_count": null,
                  "fan_club_id": null,
                  "fan_club_name": null,
                  "fan_consideration_page_revamp_eligiblity": null,
                  "has_enough_subscribers_for_ssc": null,
                  "is_fan_club_gifting_eligible": null,
                  "is_fan_club_referral_eligible": null,
                  "subscriber_count": null
                },
                "fbid_v2": "17841401291380282",
                "feed_post_reshare_disabled": false,
                "full_name": "National Geographic TV",
                "has_anonymous_profile_picture": false,
                "has_onboarded_to_text_post_app": null,
                "interop_messaging_user_fbid": "105432187515418",
                "is_active_on_text_post_app": true,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "liked_clips_count": null,
                "pk": "18091046",
                "profile_pic_id": "3865691934048399589_18091046",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                "reel_auto_archive": null,
                "show_account_transparency_details": true,
                "show_insights_terms": null,
                "third_party_downloads_enabled": 2,
                "transparency_product_enabled": false,
                "username": "natgeotv"
              },
              "wearable_attribution_info": null,
              "accessibility_caption": null,
              "are_remixes_crosspostable": true,
              "attribution_content_url": null,
              "audience": null,
              "autodub_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "boost_upsell_banner_payload": null,
              "boosted_post_id": null,
              "boosted_status": null,
              "byoa_langs": null,
              "can_modify_carousel": null,
              "can_see_insights_as_brand": false,
              "can_view_more_preview_comments": false,
              "can_viewer_reshare": true,
              "can_viewer_save": true,
              "caption": {
                "__typename": "XDTCommentDict",
                "strong_id__": "17924459310101740",
                "pk": "17924459310101740",
                "bit_flags": 0,
                "content_type": "comment",
                "1lcreated_at": 1775509207,
                "1lcreated_at_utc": 1775509207,
                "did_report_as_spam": false,
                "has_translation": null,
                "is_covered": false,
                "is_ranked_comment": false,
                "media_id": "3869523223822719896",
                "private_reply_status": 0,
                "share_enabled": false,
                "status": "Active",
                "text": "Nat Geo Explorer-at-Large @jamescameronofficial and entomologist @drsammygrams may use different tools when it comes to telling stories, but they're both devoted to sharing the wonders of the natural world. Even down to the lives of the tiniest bees.\n\nNarrated by @bertiegregory, #SecretsOfTheBees is now streaming on @DisneyPlus and @hulu.",
                "type": 1,
                "user": {
                  "__typename": "XDTUserDict",
                  "strong_id__": "18091046",
                  "id": "18091046",
                  "1fcoeff_weight": null,
                  "fbid_v2": "17841401291380282",
                  "follower_count": 7301283,
                  "full_name": "National Geographic TV",
                  "has_onboarded_to_text_post_app": null,
                  "is_active": null,
                  "is_private": false,
                  "is_verified": true,
                  "pk": "18091046",
                  "profile_pic_id": "3865691934048399589_18091046",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "social_context": null,
                  "username": "natgeotv"
                }
              },
              "caption_add_on": null,
              "caption_is_edited": false,
              "carousel_last_edited_at": null,
              "client_cache_key": "Mzg2OTUyMzIyMzgyMjcxOTg5Ng==.3",
              "clips_attribution_info": null,
              "clips_karaoke_caption": null,
              "clips_captions": null,
              "clips_captions_translations_urls": null,
              "clips_tab_pinned_user_ids": [],
              "clips_text": null,
              "coauthor_producer_can_see_organic_insights": false,
              "coauthor_producers": [
                {
                  "__typename": "XDTUserDict",
                  "strong_id__": "10506924608",
                  "id": "10506924608",
                  "full_name": "James Cameron",
                  "is_private": false,
                  "is_verified": true,
                  "pk": "10506924608",
                  "profile_pic_id": "1964371814524155358_10506924608",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "username": "jamescameronofficial"
                },
                {
                  "__typename": "XDTUserDict",
                  "strong_id__": "191074609",
                  "id": "191074609",
                  "full_name": "Hulu",
                  "is_private": false,
                  "is_verified": true,
                  "pk": "191074609",
                  "profile_pic_id": "3756416250542097738_191074609",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "username": "hulu"
                },
                {
                  "__typename": "XDTUserDict",
                  "strong_id__": "1628164961",
                  "id": "1628164961",
                  "full_name": "Samuel Ramsey",
                  "is_private": false,
                  "is_verified": false,
                  "pk": "1628164961",
                  "profile_pic_id": "2453903210149049965_1628164961",
                  "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
                  "username": "drsammygrams"
                }
              ],
              "code": "DWzTt7WE9uY",
              "comment_count": 170,
              "comment_inform_treatment": {
                "action_type": null,
                "should_have_inform_treatment": false,
                "text": "",
                "url": null
              },
              "comment_likes_enabled": true,
              "comment_threading_enabled": true,
              "comments_disabled": null,
              "community_notes_info": {
                "enable_submission_friction": false,
                "has_viewer_submitted_note": false,
                "note_submission_disabled": false
              },
              "creative_config": null,
              "creator_viewer_insights": null,
              "crosspost": null,
              "crosspost_metadata": {
                "fb_crosspost_deeplink_profile_id": null,
                "fb_crosspost_fbid": null,
                "fb_downstream_use_xpost_metadata": {
                  "downstream_use_xpost_deny_reason": "NONE"
                },
                "is_feedback_aggregated": null,
                "th_unified_feedback_row_tap_target_url": null,
                "unified_feedback_enabled": null
              },
              "deleted_reason": 0,
              "dominant_color": null,
              "fb_comment_count": null,
              "fb_like_count": null,
              "fb_play_count": null,
              "filter_type": 0,
              "fundraiser_tag": {
                "beneficiary_name": null,
                "beneficiary_username": null,
                "can_viewer_donate": null,
                "can_viewer_remove_fundraiser_tag": null,
                "contextual_title_str": null,
                "formatted_amount_raised": null,
                "formatted_fundraiser_progress_info_text": null,
                "formatted_goal_amount": null,
                "fundraiser_id": null,
                "fundraiser_owner_username": null,
                "fundraiser_title": null,
                "fundraiser_type": null,
                "has_standalone_fundraiser": false,
                "is_media_owner_fundraiser_owner": null,
                "progress_str": null,
                "show_fundraiser_owner_attribution": null,
                "thumbnail_display_url": null
              },
              "has_audio": true,
              "has_hidden_comments": null,
              "has_liked": false,
              "has_more_comments": true,
              "has_reshares": null,
              "has_shared_to_fb": 0,
              "has_tagged_users": true,
              "has_viewer_saved": null,
              "hide_view_all_comment_entrypoint": true,
              "ig_media_sharing_disabled": false,
              "ig_play_count": 420018,
              "igbio_product": null,
              "inline_composer_display_condition": null,
              "1finline_composer_imp_trigger_time": null,
              "invited_coauthor_producers": [],
              "is_artist_pick": false,
              "is_auto_created": null,
              "is_comments_gif_composer_enabled": false,
              "is_currently_promoting_by_sponsor": null,
              "is_cutout_sticker_allowed": false,
              "is_dash_eligible": 1,
              "is_eligible_for_media_note_recs_nux": null,
              "is_fb_only": null,
              "is_in_profile_grid": false,
              "is_organic_product_tagging_eligible": true,
              "is_paid_partnership": false,
              "is_post_live": null,
              "is_post_live_clips_media": false,
              "is_quiet_post": false,
              "is_reshare_of_text_post_app_media_in_ig": false,
              "is_reuse_allowed": false,
              "is_shared_from_basel": null,
              "is_third_party_downloads_eligible": false,
              "is_visual_reply_commenter_notice_enabled": true,
              "like_and_view_counts_disabled": false,
              "like_count": 5313,
              "media_attributions_data": [],
              "location": null,
              "mashup_info": null,
              "max_num_visible_preview_comments": 2,
              "media_notice": null,
              "media_overlay_info": null,
              "music_metadata": null,
              "mv_link": null,
              "number_of_qualities": 8,
              "original_media_has_visual_reply_media": false,
              "owner": {
                "__typename": "XDTUserDict",
                "strong_id__": "18091046",
                "id": "18091046",
                "can_see_quiet_post_attribution": true,
                "fbid_v2": "17841401291380282",
                "feed_post_reshare_disabled": false,
                "full_name": "National Geographic TV",
                "has_anonymous_profile_picture": false,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "pk": "18091046",
                "profile_pic_id": "3865691934048399589_18091046",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                "show_account_transparency_details": true,
                "transparency_product_enabled": false,
                "username": "natgeotv"
              },
              "photo_of_you": false,
              "play_count": 420018,
              "preview": null,
              "product_collection_tag": null,
              "product_suggestions": null,
              "product_tags": null,
              "profile_grid_control_enabled": false,
              "reshare_count": 387,
              "share_count_disabled": false,
              "shimmed_mv_link": null,
              "should_request_ads": false,
              "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
              "social_context": [],
              "sticker_translations_enabled": null,
              "subscribe_cta_visible": false,
              "threads_xpost_deny_reason": null,
              "top_likers": [],
              "translated_video_subtitles": null,
              "upcoming_event": null,
              "usertags": null,
              "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
              "1fvideo_duration": 76.28800201416016,
              "video_sticker_locales": [],
              "1fvideo_subtitles_confidence": null,
              "video_subtitles_enabled": null,
              "video_subtitles_locale": null,
              "video_subtitles_status": null,
              "video_subtitles_uri": null,
              "video_versions": [
                {
                  "height": 1280,
                  "id": "1317080756953513v",
                  "type": 101,
                  "url": "https://scontent-lax3-2.cdninstagram.com/...",
                  "width": 720
                }
              ],
              "view_count": null,
              "visibility": null,
              "visual_comment_reply_sticker_info": null,
              "visual_replies_info": null,
              "xpost_deny_reason": null,
              "xpost_deny_reason_enum": null,
              "floating_context_items": []
            }
          }
        ],
        "repost_next_max_id": "QVFCSG5IOHEtcG9fejFjTE14dEY0NXVlX1VoZWQ5b1ZCaDRkNHhpdDR1QXlodUNjcmZndkQtUFRpLWlWQ0Vta1pkc09ldlhMRGFvN0kxSDY3U1hKYmtGWA==",
        "repost_more_available": true
      }
    }
  },
  "extensions": {
    "is_final": true,
    "fulfilled_payloads": [
      {
        "label": "DeferrableSharedMedia",
        "path": [
          "1$fetch__XDTUserDict(id:$id)",
          "1$user_reposts_timeline(max_id:$max_id)",
          "repost_grid_items"
        ]
      },
      {
        "label": "DeferrableSharedMedia",
        "path": [
          "1$fetch__XDTUserDict(id:$id)",
          "1$user_reposts_timeline(max_id:$max_id)",
          "repost_grid_items"
        ]
      },
      {
        "label": "DeferrableSharedMedia",
        "path": [
          "1$fetch__XDTUserDict(id:$id)",
          "1$user_reposts_timeline(max_id:$max_id)",
          "repost_grid_items"
        ]
      }
    ],
    "server_metadata": {
      "request_start_time_ms": 1775669047333,
      "time_at_flush_ms": 1775669048592
    }
  },
  "status": "ok"
}
```

</details>

---

### GET /gql/user/stories

Web alternative to /v2/user/stories with its own raw envelope.

Items: `data.xdt_api__v1__feed__reels_media.reels_media[].items`.
Web items carry fewer fields than mobile (about 60 instead of 100), and
`video_versions` have only `type` and `url`, no sizes. Serving-viewer data
is omitted. Returns a list of Story objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/stories?user_id=787132"
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/stories",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/stories?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "xdt_api__v1__feed__reels_media": {
      "reels_media": [
        {
          "id": "787132",
          "reel_type": "user_reel",
          "items": [
            {
              "id": "4010799462782954001_787132",
              "original_height": 1334,
              "original_width": 750,
              "image_versions2": {
                "candidates": [
                  {
                    "url": "https://scontent-sjc3-1.cdninstagram.com/...",
                    "height": 1334,
                    "width": 750
                  },
                  {
                    "url": "https://scontent-sjc3-1.cdninstagram.com/...",
                    "height": 1138,
                    "width": 640
                  },
                  {
                    "url": "https://scontent-sjc3-1.cdninstagram.com/...",
                    "height": 854,
                    "width": 480
                  }
                ]
              },
              "media_type": 1,
              "pk": "4010799462782954001",
              "has_audio": null,
              "story_music_stickers": null,
              "ai_label_info": null,
              "carousel_media": null,
              "code": "DepONx8gWoR",
              "taken_at": 1792344578,
              "is_dash_eligible": null,
              "number_of_qualities": null,
              "video_versions": null,
              "visual_comment_reply_sticker_info": null,
              "story_bloks_stickers": null,
              "story_hashtags": null,
              "story_locations": null,
              "text_post_share_to_ig_story_stickers": null,
              "story_countdowns": null,
              "story_questions": null,
              "story_sliders": null,
              "link": null,
              "video_duration": null,
              "custom_list_info": null,
              "is_story_edited": false,
              "product_type": "story",
              "reshared_story_media_author": null,
              "story_app_attribution": null,
              "audience": null,
              "has_liked": null,
              "viewer_count": null,
              "viewers": [],
              "can_reshare": true,
              "__typename": "XDTMediaDict",
              "user": {
                "pk": "787132",
                "id": "787132",
                "is_ai_user": null,
                "aigm_account_label_info": {
                  "is_enabled": false
                },
                "instagram_pk": "787132",
                "interop_messaging_user_fbid": "113671860027320"
              },
              "inventory_source": null,
              "carousel_media_count": null,
              "media_overlay_info": null,
              "caption": null,
              "accessibility_caption": null,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMTVlMThmNmYtODUzOC00YWZiLWE1ZDUtNmJlNDRhNDMzYWZmNDAxMDc5OTQ2Mjc4Mjk1NDAwMSIsInNlcnZlcl90b2tlbiI6IjE3OTI0MDg3NjUyNzB8NDAxMDc5OTQ2Mjc4Mjk1NDAwMXwzNTU0ODk4MTQ2NnxiMTY0NWU4Y2I0NDFjYTU3OWJmOTJiZjlhYTIzOTNmNWRjM2ViZWNjNzY3YzhkMDRjNzMwNDZmMDFmNjQ5ZGM0In0sInNpZ25hdHVyZSI6IiJ9",
              "story_link_stickers": [
                {
                  "x": 0.49960883270048,
                  "y": 0.2632238437593,
                  "width": 0.34321766540095,
                  "height": 0.05418381945264,
                  "rotation": 0,
                  "story_link": {
                    "url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nationalgeographic.com%2Fhealth%2Farticle%2Fintrinsic-cardiac-nervous-system-mini-brain%3Fcmpid%3Dorg%253Dngp%253A%253Amc%253Dsocial%253A%253Asrc%253Dinstagram%253A%253Acmp%253Deditorial%253A%253Aadd%253Digs20261018health-intrinsiccardiacnervoussystemminibrainpremiumstandardstatichedcard%26fbclid%3DPAZXh0bgNhZW0CMTEAcGRvZgRzcnRjBmFwcF9pZAwyNTYyODEwNDA1NTgAAafgUSiS_wJ6RpK3uznA7nXoEqbV9mMe2zwcSPDfnjEIMiwqIH7UWJeEiI1D8Q_aem_27NkTmaNXKg_J3GN52Jfiw&e=AUBXUGsvlyRA1cTmXT8XUAReSXWZ9cjFMR91fhYJSvO4w-Htt0fxYgv4lO1H8t1H6vCH50e-llJy02PwnH4QtHrax9_gdtE5qU7JWE09Yg"
                  },
                  "id": "18130431910695800"
                }
              ],
              "story_bloks_tappables": null,
              "story_feed_media": null,
              "story_cta": null,
              "reel_media_background": null,
              "preview": null,
              "expiring_at": 1792430978,
              "is_paid_partnership": false,
              "sponsor_tags": null,
              "wearable_attribution_info": null,
              "has_translation": false,
              "boosted_status": null,
              "can_see_insights_as_brand": false,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "can_viewer_reshare": null,
              "ig_media_sharing_disabled": false,
              "sharing_friction_info": {
                "should_have_sharing_friction": false,
                "bloks_app_url": null
              },
              "can_reply": false
            },
            {
              "id": "4011301822208738497_787132",
              "original_height": 2000,
              "original_width": 1125,
              "image_versions2": {
                "candidates": [
                  {
                    "url": "https://scontent-sjc3-1.cdninstagram.com/...",
                    "height": 2000,
                    "width": 1125
                  },
                  {
                    "url": "https://scontent-sjc3-1.cdninstagram.com/...",
                    "height": 1280,
                    "width": 720
                  },
                  {
                    "url": "https://scontent-sjc3-1.cdninstagram.com/...",
                    "height": 1138,
                    "width": 640
                  }
                ]
              },
              "media_type": 1,
              "pk": "4011301822208738497",
              "has_audio": null,
              "story_music_stickers": null,
              "ai_label_info": null,
              "carousel_media": null,
              "code": "DerAcEnoQTB",
              "taken_at": 1792404459,
              "is_dash_eligible": null,
              "number_of_qualities": null,
              "video_versions": null,
              "visual_comment_reply_sticker_info": null,
              "story_bloks_stickers": null,
              "story_hashtags": null,
              "story_locations": null,
              "text_post_share_to_ig_story_stickers": null,
              "story_countdowns": null,
              "story_questions": null,
              "story_sliders": null,
              "link": null,
              "video_duration": null,
              "custom_list_info": null,
              "is_story_edited": false,
              "product_type": "story",
              "reshared_story_media_author": null,
              "story_app_attribution": null,
              "audience": null,
              "has_liked": null,
              "viewer_count": null,
              "viewers": [],
              "can_reshare": true,
              "__typename": "XDTMediaDict",
              "user": {
                "pk": "787132",
                "id": "787132",
                "is_ai_user": null,
                "aigm_account_label_info": {
                  "is_enabled": false
                },
                "instagram_pk": "787132",
                "interop_messaging_user_fbid": "113671860027320"
              },
              "inventory_source": null,
              "carousel_media_count": null,
              "media_overlay_info": null,
              "caption": null,
              "accessibility_caption": null,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMTVlMThmNmYtODUzOC00YWZiLWE1ZDUtNmJlNDRhNDMzYWZmNDAxMTMwMTgyMjIwODczODQ5NyIsInNlcnZlcl90b2tlbiI6IjE3OTI0MDg3NjUyNzB8NDAxMTMwMTgyMjIwODczODQ5N3wzNTU0ODk4MTQ2NnxmMDYwMDM5NWRlMWRjNGEzNDc5OWM0NWRhODkyODU1MzgwYjNiYjJjZTI1NDRjODk5ZTM3OGZjYzMxMWE2ZTcwIn0sInNpZ25hdHVyZSI6IiJ9",
              "story_link_stickers": [
                {
                  "x": 0.5,
                  "y": 0.2645,
                  "width": 0.43220757490794,
                  "height": 0.068345180368423,
                  "rotation": 0,
                  "story_link": {
                    "url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nationalgeographic.com%2Fpremium%2Farticle%2Fappalachian-mountains-ancient-geology-modern-horror-stories%3Fcmpid%3Dorg%253Dngp%253A%253Amc%253Dsocial%253A%253Asrc%253Dinstagram%253A%253Acmp%253Deditorial%253A%253Aadd%253Digs20261019environment-hauntedappalachiapremiumstandardstatichedcard%26fbclid%3DPAZXh0bgNhZW0CMTEAcGRvZgRzcnRjBmFwcF9pZAwyNTYyODEwNDA1NTgAAac39O83Oalu1lpNOMMIP6CqDYNIZW6DNfTwQNiBurBiHLWtuj5ydql5jE-uyg_aem_l-1DZeRNx4rIdZ2Zd3xmDA&e=AUDdqdj2DI2pW5m_ggP8aPr4WYwjyKH3qBa_JxhbOFdmoF4z7l_S4h1dL-iF4u9la6xKo4r8Q4ArrB8XajxlTl8CiHJKaa9iB0kTeQD-rg"
                  },
                  "id": "18134289820668689"
                }
              ],
              "story_bloks_tappables": null,
              "story_feed_media": null,
              "story_cta": null,
              "reel_media_background": null,
              "preview": null,
              "expiring_at": 1792490859,
              "is_paid_partnership": false,
              "sponsor_tags": null,
              "wearable_attribution_info": null,
              "has_translation": false,
              "boosted_status": null,
              "can_see_insights_as_brand": false,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "can_viewer_reshare": null,
              "ig_media_sharing_disabled": false,
              "sharing_friction_info": {
                "should_have_sharing_friction": false,
                "bloks_app_url": null
              },
              "can_reply": false
            }
          ],
          "user": {
            "pk": "787132",
            "id": "787132",
            "username": "natgeo",
            "__typename": "XDTUserDict",
            "interop_messaging_user_fbid": "113671860027320",
            "user_id": "787132",
            "profile_pic_url": "https://scontent-sjc3-1.cdninstagram.com/...",
            "is_private": false,
            "is_verified": true,
            "aigm_account_label_info": {
              "attribution_label_text": null,
              "is_auto_detected": false,
              "is_enabled": false,
              "is_manually_enabled": false
            },
            "transparency_label": null,
            "transparency_product": null,
            "transparency_product_enabled": false
          },
          "seen": 0,
          "cover_media": null,
          "title": null,
          "can_reshare": true,
          "latest_reel_media": 1792404459,
          "muted": null
        }
      ],
      "unviewable_authors_infos": []
    }
  },
  "extensions": {
    "server_metadata": {
      "request_start_time_ms": 1792408765013,
      "time_at_flush_ms": 1792408765342
    },
    "is_final": true
  }
}
```

</details>

---

### GET /gql/user/stories/typed

Return one typed user with stories from the standalone reels query. Returns a list of Story objects.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/stories/typed?user_id=787132"
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/stories/typed",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/stories/typed?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
[
  {
    "pk": "787132",
    "id": "787132",
    "username": null,
    "full_name": "",
    "profile_pic_url": null,
    "profile_pic_url_hd": null,
    "is_private": null,
    "stories": [
      {
        "pk": "4029055057109491368",
        "id": "4029055057109491368_787132",
        "code": "DfqFDpDgJ6o",
        "taken_at": "2026-11-12T22:00:08Z",
        "media_type": 2,
        "product_type": "story",
        "thumbnail_url": "https://scontent-fra5-1.cdninstagram.com/...",
        "user": {
          "pk": "787132",
          "id": "787132",
          "username": null,
          "full_name": "",
          "profile_pic_url": null,
          "profile_pic_url_hd": null,
          "is_private": null,
          "stories": [],
          "is_verified": null,
          "account_badges": null
        },
        "video_url": "https://scontent-fra3-1.cdninstagram.com/...",
        "video_duration": 18.0,
        "sponsor_tags": [
          {
            "pk": "1165531538",
            "id": "1165531538",
            "username": "rolex",
            "full_name": "",
            "profile_pic_url": null,
            "profile_pic_url_hd": null,
            "is_private": null,
            "stories": [],
            "is_verified": null,
            "account_badges": null
          }
        ],
        "mentions": [],
        "links": [],
        "hashtags": [],
        "locations": [],
        "stickers": [
          {
            "id": "18111485849285361",
            "type": "gif",
            "x": 0.5,
            "y": 0.82065217391304,
            "z": 1000005,
            "width": 0.39194194639938,
            "height": 0.061906866275745,
            "rotation": 0.0,
            "story_link": {
              "url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nationalgeographic.com%2Four-one-ocean%2Fimmersive%3Fcmpid%3Dorg%253Dngp%253A%253Amc%253Dsocial%253A%253Asrc%253Dinstagram%253A%253Acmp%253Dsp_rolex-oceans-2025---2026-%2528sponsored%2529%253A%253Aadd%253Digs20261112environment-ouroneoceanfree%26fbclid%3DPAZXh0bgNhZW0CMTEAcGRvZgJzcnRjBmFwcF9pZA85MzY2MTk3NDMzOTI0NTkAAaeEQqGtRMpgPKP5fRBhri2sYDWc0wjxr_cpwYMIukMIk59JeH5GSpZwhVwkOQ_aem_wsEwB8qz7LY7SG7YjsB-zw&e=AUAzvJ_zZGfpas9o_sYbBb2FX64paKezbWVOwlJqUmelOaesh73QcM-5q4qtIyEbk3utukL6kvkgb8L3wv3Lqt7Icn8CnnlVqpVTEG5VKznOXvd5EJ-b_pvXNhmbzNGQGXhgF0PVysOwZPM6WN0V5QFQ",
              "link_title": null,
              "link_type": null,
              "display_url": null
            },
            "extra": {}
          }
        ],
        "medias": []
      }
    ],
    "is_verified": null,
    "account_badges": null
  }
]
```

</details>

---

### GET /gql/user/web_profile_info

Get user profile info by user id (GraphQL web_profile_info)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User Id |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/web_profile_info?user_id=787132"
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_web_profile_info_gql(user_id="787132")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/web_profile_info",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/web_profile_info?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "gating": null,
  "fbid_v2": "17841400573960012",
  "is_memorialized": false,
  "is_private": false,
  "has_story_archive": null,
  "is_coppa_enforced": false,
  "supervision_info": null,
  "is_regulated_c18": false,
  "regulated_news_in_locations": null,
  "bio_links": [
    {
      "image_url": "",
      "is_pinned": false,
      "link_type": "external",
      "lynx_url": "https://l.instagram.com/?u=http%3A%2F%2Fvisitstore.bio%2Fnatgeo%3Futm_source%3Dig%26utm_medium%3Dsocial%26utm_content%3Dlink_in_bio%26fbclid%3DPAZXh0bgNhZW0CMTEAc3J0YwZhcHBfaWQPOTM2NjE5NzQzMzkyNDU5AAGn_v952RdNO6yMUCTFbgykw-5EG-3Au3ZiHUyUrer18pY5hJgZCZaldokedhM_aem_0m1d1pihdTPuz9GU7q0FNg&e=AT6yIGHJ_8Op_8vOKM_f6oJbouft3SY9QZyloeo7tPcqX4JSNuBOyDoTiDMRh5_sAj25ZyBd-Dnxe5EjKa5cWUEkPOCL6eYftFa_hZ9omt90Z20pVbfkUWQgWIJsS2W_o5qJYcjUNQWn",
      "media_accent_color_hex": "",
      "media_type": "none",
      "title": "",
      "url": "http://visitstore.bio/natgeo",
      "creation_source": "NONE"
    }
  ],
  "linked_fb_info": null,
  "text_post_app_badge_label": "natgeo",
  "show_text_post_app_badge": true,
  "username": "natgeo",
  "pk": "787132",
  "live_broadcast_visibility": null,
  "live_broadcast_id": null,
  "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
  "hd_profile_pic_url_info": {
    "url": "https://scontent-lga3-3.cdninstagram.com/..."
  },
  "is_unpublished": false,
  "latest_reel_media": 1775659002,
  "has_profile_pic": null,
  "profile_pic_genai_tool_info": null,
  "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
  "full_name": "National Geographic",
  "is_verified": true,
  "show_account_transparency_details": true,
  "account_type": 2,
  "follower_count": 274988955,
  "mutual_followers_count": 0,
  "profile_context_links_with_user_ids": [],
  "profile_context_facepile_users": [],
  "address_street": "",
  "city_name": "",
  "is_business": true,
  "zip": "",
  "biography_with_entities": {
    "entities": []
  },
  "category": "",
  "should_show_category": false,
  "is_ring_creator": false,
  "show_ring_award": false,
  "ring_creator_metadata": {
    "profile_background_color": null
  },
  "account_badges": [],
  "ai_agent_type": null,
  "external_lynx_url": null,
  "external_url": null,
  "pronouns": [],
  "transparency_label": null,
  "transparency_product": null,
  "hide_creator_marketplace_badge": false,
  "id": "787132",
  "has_chaining": true,
  "remove_message_entrypoint": false,
  "is_embeds_disabled": false,
  "is_cannes": false,
  "is_professional_account": null,
  "following_count": 193,
  "media_count": 31529,
  "total_clips_count": 1,
  "latest_besties_reel_media": null,
  "reel_media_seen_timestamp": null
}
```

</details>

---

## Deprecated endpoints

These endpoints are deprecated — use the recommended alternatives. Retired ones respond with **410 Gone** and are never charged (see [Response Codes](../response-codes.md)); the rest still work but will be removed in a future version.

### ~~GET /g1/user/followers~~

!!! warning
    WARNING: Use /g2/user/followers. Get a user followers via legacy public GraphQL (one request required)

### ~~GET /g1/user/following~~

!!! warning
    WARNING: Use /g2/user/following. Get a user following via legacy public GraphQL (one request required)

### ~~GET /gql/comment/likers~~

!!! warning
    WARNING: Preferable to use /gql/comment/likers/chunk

### ~~GET /gql/comments~~

!!! warning
    Use /v1/media/comments/chunk or /v2/media/comments instead

### ~~GET /gql/comments/chunk~~

!!! warning
    Use /v1/media/comments/chunk or /v2/media/comments instead

### ~~GET /gql/comments/threaded~~

!!! warning
    Use /v2/media/comments/replies instead

### ~~GET /gql/comments/threaded/chunk~~

!!! warning
    Use /v2/media/comments/replies instead

### ~~GET /gql/user/by/id~~

!!! warning
    User By Id

### ~~GET /gql/user/by/username~~

!!! warning
    Get user object by username (one request required)

### ~~GET /gql/user/followers~~

!!! warning
    WARNING: Use /g2/user/followers. Get a user followers (one request is required for every 46 followers)

### ~~GET /gql/user/following~~

!!! warning
    WARNING: Use /v2/user/following. Get a user following (one request is required for every 46 following)

### ~~GET /gql/user/related/profiles~~

!!! warning
    Gone: use /v2/user/suggested/profiles

---

**Ready to integrate?** First 100 requests free — [Get your API key →](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-gql){ target=_blank }
