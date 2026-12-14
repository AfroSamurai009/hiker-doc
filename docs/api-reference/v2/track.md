---
title: "Audio track endpoints (REST v2)"
description: "Get an audio track by ID or canonical ID and the reels that use it."
---

# Audio track endpoints (REST v2)

Get an audio track by ID or canonical ID and the reels that use it.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v2/track/by/id`](#get-v2trackbyid) | Audio track and the reels that use it, by track ID |
| [`/v2/track/stream/by/id`](#get-v2trackstreambyid) | Audio track and its reels, in the streamed format of the app |
| [`/v2/track/by/canonical/id`](#get-v2trackbycanonicalid) | Audio track and the reels that use it, by canonical ID |

## <span class="http-method">GET</span> `/v2/track/by/id` { #get-v2trackbyid .endpoint data-toc-label="/v2/track/by/id" }

Audio track and the reels that use it, by track ID.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `track_id` | string | Yes | Audio track ID |
| `page_id` | string | No | Use value of field `next_page_id` from response for getting next page. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/track/by/id?track_id=797665381922277"
    # Next page: add page_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.track_by_id_v2(track_id="797665381922277")
    # Next page: cl.track_by_id_v2(track_id="797665381922277", page_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/track/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"track_id": "797665381922277"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/track/by/id?track_id=797665381922277",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Audio/track_by_id_v2_track_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "items": [
      {
        "media": {
          "id": "3850138881320827923_79781968701",
          "strong_id__": "3850138881320827923_79781968701",
          "pk": 3850138881320827923,
          "fbid": 17974788746843813,
          "media_type": 2,
          "like_and_view_counts_disabled": false,
          "code": "DVucOnlDDwT",
          "taken_at": 1773192366,
          "product_type": "clips",
          "caption_is_edited": false,
          "can_viewer_reshare": true,
          "can_viewer_save": true,
          "comment_count": 6,
          "are_remixes_crosspostable": true,
          "video_versions": [
            {
              "url": "https://scontent-iad6-1.cdninstagram.com/...",
              "height": 1280,
              "width": 720,
              "type": 101,
              "id": "1407756730618454v",
              "fallback": null,
              "url_expiration_timestamp_us": null,
              "bandwidth": 527791
            }
          ],
          "image_versions2": {
            "candidates": [
              {
                "estimated_scans_sizes": [
                  7373,
                  14746,
                  22120
                ],
                "height": 1136,
                "scans_profile": "e15",
                "url": "https://scontent-iad6-1.cdninstagram.com/...",
                "width": 640
              }
            ],
            "additional_candidates": {
              "first_frame": {
                "estimated_scans_sizes": [
                  7373,
                  14746,
                  22120
                ],
                "height": 1136,
                "scans_profile": "e15",
                "url": "https://scontent-iad3-1.cdninstagram.com/...",
                "width": 640
              },
              "igtv_first_frame": {
                "estimated_scans_sizes": [
                  7373,
                  14746,
                  22120
                ],
                "height": 1136,
                "scans_profile": "e15",
                "url": "https://scontent-iad3-1.cdninstagram.com/...",
                "width": 640
              },
              "smart_frame": null
            },
            "animated_thumbnail_spritesheet_info_candidates": {
              "default": {
                "max_thumbnails_per_sprite": 18,
                "rendered_width": 96,
                "sprite_height": 1920,
                "sprite_width": 2160,
                "sprite_urls": [
                  "https://scontent-iad6-1.cdninstagram.com/v/t51.71878-15/649317435_840444275759419_2781083103404627934_n.jpg?_nc_cat=109&…"
                ],
                "thumbnail_duration": 0.066666666666667,
                "thumbnail_height": 640,
                "thumbnail_width": 360,
                "thumbnails_per_row": 6,
                "total_thumbnail_num_per_sprite": 18,
                "video_length": 9.352
              }
            },
            "smart_thumbnail_enabled": null
          },
          "has_audio": true,
          "like_count": 337,
          "locations": [],
          "is_dash_eligible": 1,
          "is_unified_video": false,
          "video_subtitles_locale": "en_US",
          "community_notes_info": {
            "has_viewer_submitted_note": false,
            "note_submission_disabled": false,
            "enable_submission_friction": false,
            "is_eligible_for_request_a_note": true
          },
          "enable_media_notes_production": true,
          "play_count": 7599,
          "ig_play_count": 7599,
          "is_third_party_downloads_eligible": true,
          "original_width": 808,
          "original_height": 1440,
          "is_reuse_allowed": true,
          "has_shared_to_fb": 0,
          "reshare_count": 22,
          "has_privately_liked": false,
          "ig_media_sharing_disabled": false,
          "original_media_has_visual_reply_media": false,
          "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQXA5TVNQSkpfNEpCek00UWRrNjJXWkYzODUwMTM4…",
          "has_views_fetching": true,
          "video_duration": 9.356,
          "is_post_live_clips_media": false,
          "is_quiet_post": false,
          "is_comments_gif_composer_enabled": true,
          "has_high_risk_gen_ai_inform_treatment": false,
          "clips_tab_pinned_user_ids": [],
          "gen_ai_chat_with_ai_cta_info": null,
          "collaborator_edit_eligibility": false,
          "number_of_qualities": 2,
          "related_ads_pivots_media_info": "USER_NOT_IN_TEST_GROUP",
          "is_artist_pick": false,
          "translated_langs_for_autodub": [],
          "subtype_name_for_REST__": "XDTClipsMedia",
          "is_eligible_for_poe": false,
          "original_lang_for_translations": "en",
          "eligible_insights_entrypoints": "NONE",
          "clips_demotion_control": {
            "confirmation_body": "We'll suggest fewer posts like this.",
            "confirmation_icon": "none",
            "confirmation_style": "bottomsheet",
            "confirmation_title": "Post hidden",
            "confirmation_title_style": "large_left",
            "enable_word_wrapping": true,
            "followup_options": [
              {
                "data": "author_id:79781968701",
                "demotion_control": {
                  "confirmation_body": "We won't suggest posts from zabbyygotnoluck.",
                  "confirmation_icon": "eye-off-pano",
                  "confirmation_style": "bottomsheet",
                  "undo_style": "inline"
                },
                "id": "dislike_author",
                "show_icon": true,
                "style": null,
                "text": "Don't suggest posts from zabbyygotnoluck"
              }
            ],
            "title": "Not interested",
            "title_style": "normal",
            "undo_style": "top_right"
          },
          "igbio_product": null,
          "hidden_likes_string_variant": -1,
          "is_social_ufi_disabled": false,
          "boost_unavailable_reason": null,
          "boost_unavailable_identifier": null,
          "boost_unavailable_reason_v2": null,
          "client_cache_key": "Mzg1MDEzODg4MTMyMDgyNzkyMw==.3",
          "can_reply": false,
          "media_repost_count": 39,
          "media_attributions_data": [],
          "media_ui_attributions_data": [],
          "creator_product_link_infos": [],
          "can_view_more_preview_comments": false,
          "video_codec": "av01.0.08M.08.0.111.01.01.01.0",
          "mezql_token": "",
          "has_tagged_users": false,
          "is_eligible_content_for_post_roll_ad": false,
          "is_cutout_sticker_allowed": true,
          "is_photo_comments_composer_enabled_for_author": false,
          "hide_view_all_comment_entrypoint": true,
          "has_liked": false,
          "is_organic_product_tagging_eligible": true,
          "view_state_item_type": 128,
          "top_likers": [],
          "video_sticker_locales": [],
          "is_paid_partnership": false,
          "is_in_profile_grid": false,
          "is_tagged_media_shared_to_viewer_profile_grid": false,
          "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
          "inventory_source": "recommended_clips_chaining_model",
          "integrity_review_decision": "pending",
          "has_delayed_metadata": false,
          "filter_type": 702,
          "deleted_reason": 0,
          "device_timestamp": 1773192338795557,
          "is_reshare_of_text_post_app_media_in_ig": false,
          "timeline_pinned_user_ids": [],
          "is_open_to_public_submission": false,
          "profile_grid_control_enabled": false,
          "can_see_insights_as_brand": false,
          "media_reposter_bottomsheet_enabled": false,
          "coauthor_producer_can_see_organic_insights": false,
          "share_count_disabled": false,
          "is_visual_reply_commenter_notice_enabled": true,
          "should_request_ads": false,
          "subscribe_cta_visible": false,
          "lat": 33.6992,
          "lng": 73.0393,
          "location": {
            "address": "",
            "city": "",
            "external_source": "facebook_places",
            "facebook_places_id": 111501225536407,
            "has_viewer_saved": false,
            "lat": 33.6992,
            "lng": 73.0393,
            "name": "Islamabad, Pakistan",
            "pk": 219790614,
            "short_name": "Islamabad"
          },
          "sharing_friction_info": {
            "bloks_app_url": null,
            "sharing_friction_payload": null,
            "should_have_sharing_friction": false
          },
          "media_overlay_info": null,
          "media_notes": {
            "items": []
          },
          "fb_user_tags": {
            "in": []
          },
          "coauthor_producers": [],
          "crosspost_metadata": {
            "fb_downstream_use_xpost_metadata": {
              "downstream_use_xpost_deny_reason": "NONE"
            }
          },
          "cutout_sticker_info": [],
          "invited_coauthor_producers": [],
          "gen_ai_detection_method": {
            "detection_method": "NONE"
          },
          "floating_context_items": [],
          "comment_inform_treatment": {
            "should_have_inform_treatment": false,
            "text": "",
            "action_type": null,
            "url": null
          },
          "creative_config": null,
          "fundraiser_tag": {
            "has_standalone_fundraiser": false
          },
          "caption": {
            "strong_id__": "17974788758843813",
            "pk": "17974788758843813",
            "bit_flags": 0,
            "content_type": "comment",
            "created_at": 1773192368,
            "created_at_utc": 1773192368,
            "did_report_as_spam": false,
            "is_covered": false,
            "is_ranked_comment": false,
            "media_id": 3850138881320827923,
            "private_reply_status": 0,
            "share_enabled": false,
            "status": "Active",
            "text": "It is what it is\n.\n.\n.\n.\n#fypppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp #trending #explorepage #fyp #truth",
            "type": 1,
            "user": {
              "strong_id__": "79781968701",
              "id": "79781968701",
              "pk": 79781968701,
              "pk_id": "79781968701",
              "username": "zabbyygotnoluck",
              "full_name": "🐢",
              "is_private": false,
              "is_verified": false,
              "profile_pic_id": "3795500231081862980_79781968701",
              "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
              "fbid_v2": 17841479701042746,
              "is_unpublished": false
            },
            "user_id": 79781968701
          },
          "report_info": {
            "has_viewer_submitted_report": false
          },
          "music_metadata": null,
          "social_context": [],
          "meta_ai_suggested_prompts": [],
          "user": {
            "is_embeds_disabled": false,
            "id": "79781968701",
            "pk": 79781968701,
            "pk_id": "79781968701",
            "strong_id__": "79781968701",
            "fbid_v2": 17841479701042746,
            "profile_pic_id": "3795500231081862980_79781968701",
            "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
            "eligible_for_text_app_activation_badge": false,
            "interop_messaging_user_fbid": 17844849570656702,
            "username": "zabbyygotnoluck",
            "full_name": "🐢",
            "is_private": false,
            "is_unpublished": false,
            "is_verified": false,
            "is_ring_creator": false,
            "show_ring_award": false,
            "show_account_transparency_details": true,
            "transparency_product_enabled": false,
            "third_party_downloads_enabled": 1,
            "feed_post_reshare_disabled": false,
            "is_favorite": false,
            "account_badges": [],
            "account_type": 3,
            "has_anonymous_profile_picture": false,
            "latest_reel_media": 1775630101,
            "fan_club_info": {
              "autosave_to_exclusive_highlight": null,
              "connected_member_count": null,
              "fan_club_id": null,
              "fan_club_name": null,
              "fan_consideration_page_revamp_eligiblity": null,
              "has_enough_subscribers_for_ssc": null,
              "is_fan_club_gifting_eligible": null,
              "is_fan_club_referral_eligible": null,
              "subscriber_count": null,
              "has_created_ssc": null,
              "is_free_trial_eligible": null,
              "largest_public_bc_id": null,
              "should_show_playlists_in_profile_tab": null
            },
            "user_activation_info": {}
          }
        }
      }
    ],
    "audio_page_reporting_id": "18418316059067428",
    "formatted_media_count": "62K reels",
    "music_canonical_id": "18418316059067428",
    "auto_created_reels_preview_metadata": [],
    "audio_page_segments": [],
    "metadata": {
      "additional_audio_info": null,
      "music_info": {
        "music_asset_info": {
          "allows_saving": false,
          "artist_id": "809884139518766",
          "audio_asset_id": "756771613246540",
          "audio_cluster_id": "797665381922277",
          "cover_artwork_thumbnail_uri": "https://scontent-xxc1-1.cdninstagram.com/...",
          "cover_artwork_uri": "https://scontent-xxc1-1.cdninstagram.com/...",
          "dark_message": null,
          "display_artist": "Kendrick Lamar",
          "duration_in_ms": 383639,
          "fast_start_progressive_download_url": "https://scontent-xxc1-1.cdninstagram.com/...",
          "has_lyrics": true,
          "highlight_start_times_in_ms": [
            7000,
            46500,
            189000
          ],
          "id": "756771613246540",
          "ig_username": "kendricklamar",
          "is_eligible_for_audio_effects": true,
          "is_eligible_for_vinyl_sticker": true,
          "is_explicit": true,
          "licensed_music_subtype": "DEFAULT",
          "lyrics": {
            "phrases": [
              {
                "end_time_in_ms": 1597,
                "phrase": "Eurt si em tuoba yas yeht gnihtyrevE",
                "start_time_in_ms": 110,
                "word_offsets": [
                  {
                    "end_index": 4,
                    "end_offset_ms": 164,
                    "start_index": 0,
                    "start_offset_ms": 0,
                    "trailing_space": true
                  }
                ]
              }
            ]
          },
          "reactive_audio_download_url": null,
          "sanitized_title": null,
          "song_monetization_info": "REVSHARE",
          "spotify_track_metadata": {
            "spotify_listen_uri": "https://open.spotify.com/track/77DRzu7ERs0TX3roZcre7Q?utm_source=instagram&utm_medium=listen",
            "spotify_track_id": "77DRzu7ERs0TX3roZcre7Q"
          },
          "subtitle": "",
          "title": "euphoria",
          "web_30s_preview_download_url": null
        },
        "music_canonical_id": 18418316059067428,
        "music_consumption_info": {
          "allow_media_creation_with_music": true,
          "audio_asset_start_time_in_ms": 44853,
          "audio_filter_infos": [],
          "audio_muting_info": {
            "allow_audio_editing": false,
            "mute_audio": false,
            "mute_reason_str": "",
            "show_muted_audio_toast": false
          },
          "contains_lyrics": null,
          "derived_content_id": null,
          "display_labels": null,
          "formatted_clips_media_count": "62K reels",
          "ig_artist": {
            "full_name": "Kendrick Lamar",
            "id": "187131400",
            "is_private": false,
            "is_verified": true,
            "pk": 187131400,
            "pk_id": "187131400",
            "profile_pic_id": "1476724419400809943_187131400",
            "profile_pic_url": "https://scontent-xxc1-1.cdninstagram.com/...",
            "strong_id__": "187131400",
            "username": "kendricklamar"
          },
          "is_bookmarked": false,
          "is_trending_in_clips": true,
          "overlap_duration_in_ms": 9333,
          "placeholder_profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/...",
          "previous_trend_rank": null,
          "should_allow_music_editing": false,
          "should_mute_audio": false,
          "should_mute_audio_reason": "",
          "should_mute_audio_reason_type": null,
          "should_render_soundwave": false,
          "trend_rank": null,
          "user_notes": null,
          "related_audios": []
        }
      },
      "original_sound_info": null
    },
    "audio_ranking_info": {
      "best_audio_cluster_id": "797665381922277"
    },
    "is_music_page_restricted": false,
    "available_tabs": [
      "clips"
    ],
    "media_count": {
      "clips_count": 62787,
      "photos_count": 0
    },
    "spotify_track_metadata": {
      "spotify_listen_uri": "https://open.spotify.com/track/77DRzu7ERs0TX3roZcre7Q?utm_source=instagram&utm_medium=listen",
      "spotify_track_id": "77DRzu7ERs0TX3roZcre7Q"
    },
    "paging_info": {
      "max_id": "Gsam8OHQvLq47mqgxv3wy9TB5Wr4k-X4ha68oGu4y_qQ7Km49WrilojA0uTw7mr8mZHp2NjOk2uU_Zb48bHujmv21M7Um6HX_2qK2-_A_trCrGucu-SI7NbG…",
      "more_available": true
    },
    "status": "ok",
    "status_code": "200"
  },
  "next_page_id": "8159a6af88de47e24187450a7298b6c1af4dbec92de13035323eefa5888632a2"
}
```

</details>

## <span class="http-method">GET</span> `/v2/track/stream/by/id` { #get-v2trackstreambyid .endpoint data-toc-label="/v2/track/stream/by/id" }

Audio track and its reels, in the streamed format of the app.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `track_id` | string | Yes | Audio track ID |
| `page_id` | string | No | Use value of field `next_page_id` from response for getting next page. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/track/stream/by/id?track_id=797665381922277"
    # Next page: add page_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.track_stream_by_id_v2(track_id="797665381922277")
    # Next page: cl.track_stream_by_id_v2(track_id="797665381922277", page_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/track/stream/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"track_id": "797665381922277"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/track/stream/by/id?track_id=797665381922277",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Audio/track_stream_by_id_v2_track_stream_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "stream_rows": [
      {
        "items": [
          {
            "media": {
              "id": "3850138881320827923",
              "image_versions2": {
                "candidates": [
                  {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-det1-1.cdninstagram.com/...",
                    "width": 640
                  }
                ]
              },
              "media_type": 2,
              "original_height": 1280,
              "original_width": 720,
              "pk": 3850138881320827923,
              "play_count": 7599
            }
          }
        ],
        "is_media_preview": true,
        "music_page_response": {
          "paging_info": {
            "more_available": false
          },
          "music_canonical_id": "",
          "audio_page_reporting_id": "",
          "formatted_media_count": "62K reels",
          "metadata": {
            "additional_audio_info": null,
            "creative_config_info": null,
            "music_info": null,
            "original_sound_info": null
          },
          "audio_page_segments": [],
          "spotify_track_metadata": {
            "spotify_listen_uri": "https://open.spotify.com/track/77DRzu7ERs0TX3roZcre7Q?utm_source=instagram&utm_medium=listen",
            "spotify_track_id": "77DRzu7ERs0TX3roZcre7Q"
          },
          "is_music_page_restricted": false
        },
        "status": "ok"
      }
    ]
  },
  "next_page_id": "67db34f12f6db4698962cec6b683e93e0bf5e870a8785d692573249ea5a3075d"
}
```

</details>

## <span class="http-method">GET</span> `/v2/track/by/canonical/id` { #get-v2trackbycanonicalid .endpoint data-toc-label="/v2/track/by/canonical/id" }

Audio track and the reels that use it, by canonical ID.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `canonical_id` | string | Yes | Canonical ID of the audio track |
| `page_id` | string | No | Use value of field `next_page_id` from response for getting next page. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/track/by/canonical/id?canonical_id=1218296241668996"
    # Next page: add page_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.track_by_canonical_id_v2(canonical_id="1218296241668996")
    # Next page: cl.track_by_canonical_id_v2(canonical_id="1218296241668996", page_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/track/by/canonical/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"canonical_id": "1218296241668996"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/track/by/canonical/id?canonical_id=1218296241668996",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Audio/track_by_canonical_id_v2_track_by_canonical_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "items": [
      {
        "media": {
          "id": "3868052832651473281_76266718626",
          "strong_id__": "3868052832651473281_76266718626",
          "pk": 3868052832651473281,
          "fbid": 18583093348014115,
          "media_type": 2,
          "like_and_view_counts_disabled": false,
          "code": "DWuFY62onGB",
          "taken_at": 1775328022,
          "product_type": "clips",
          "caption_is_edited": true,
          "can_viewer_reshare": true,
          "can_viewer_save": true,
          "comment_count": 1,
          "are_remixes_crosspostable": true,
          "video_versions": [
            {
              "url": "https://scontent-lax3-1.cdninstagram.com/...",
              "height": 1280,
              "width": 720,
              "type": 101,
              "id": "26505611162368703v",
              "fallback": null,
              "url_expiration_timestamp_us": null,
              "bandwidth": 1519727
            }
          ],
          "image_versions2": {
            "candidates": [
              {
                "estimated_scans_sizes": [
                  7046,
                  14092,
                  21139
                ],
                "height": 960,
                "scans_profile": "e15",
                "url": "https://scontent-lax3-1.cdninstagram.com/...",
                "width": 540
              }
            ],
            "additional_candidates": {
              "first_frame": {
                "estimated_scans_sizes": [
                  3485,
                  6971,
                  10457
                ],
                "height": 1136,
                "scans_profile": "e15",
                "url": "https://scontent-lax3-1.cdninstagram.com/...",
                "width": 640
              },
              "igtv_first_frame": {
                "estimated_scans_sizes": [
                  3485,
                  6971,
                  10457
                ],
                "height": 1136,
                "scans_profile": "e15",
                "url": "https://scontent-lax3-1.cdninstagram.com/...",
                "width": 640
              },
              "smart_frame": null
            },
            "scrubber_spritesheet_info_candidates": {
              "default": {
                "sprite_urls": [
                  "https://scontent-lax7-1.cdninstagram.com/v/t51.71878-15/658529746_1513124720504589_4515489554761440094_n.jpg?_nc_cat=111…"
                ],
                "file_size_kb": 288,
                "max_thumbnails_per_sprite": 105,
                "rendered_width": 96,
                "sprite_height": 1232,
                "sprite_width": 1500,
                "thumbnail_duration": 0.29046666666667,
                "thumbnail_height": 176,
                "thumbnail_width": 100,
                "thumbnails_per_row": 15,
                "total_thumbnail_num_per_sprite": 105,
                "video_length": 30.499
              }
            },
            "smart_thumbnail_enabled": null
          },
          "has_audio": true,
          "like_count": 216,
          "locations": [],
          "is_dash_eligible": 1,
          "is_unified_video": false,
          "video_subtitles_locale": "en_US",
          "community_notes_info": {
            "has_viewer_submitted_note": false,
            "note_submission_disabled": false,
            "enable_submission_friction": false,
            "is_eligible_for_request_a_note": true
          },
          "enable_media_notes_production": true,
          "play_count": 3230,
          "ig_play_count": 3230,
          "is_third_party_downloads_eligible": false,
          "original_width": 720,
          "original_height": 1280,
          "is_reuse_allowed": true,
          "has_shared_to_fb": 0,
          "reshare_count": 31,
          "has_privately_liked": false,
          "ig_media_sharing_disabled": false,
          "original_media_has_visual_reply_media": false,
          "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQXV3UGZmTnl3MTM1WFFqU2VnTV91d0gzODY4MDUy…",
          "has_views_fetching": true,
          "video_duration": 30.487,
          "is_post_live_clips_media": false,
          "is_quiet_post": false,
          "is_comments_gif_composer_enabled": true,
          "has_high_risk_gen_ai_inform_treatment": false,
          "clips_tab_pinned_user_ids": [],
          "gen_ai_chat_with_ai_cta_info": null,
          "collaborator_edit_eligibility": false,
          "number_of_qualities": 3,
          "related_ads_pivots_media_info": "USER_NOT_IN_TEST_GROUP",
          "is_artist_pick": false,
          "translated_langs_for_autodub": [],
          "subtype_name_for_REST__": "XDTClipsMedia",
          "is_eligible_for_poe": false,
          "original_lang_for_translations": "en",
          "eligible_insights_entrypoints": "NONE",
          "clips_demotion_control": {
            "confirmation_body": "We'll suggest fewer posts like this.",
            "confirmation_icon": "none",
            "confirmation_style": "bottomsheet",
            "confirmation_title": "Post hidden",
            "confirmation_title_style": "large_left",
            "enable_word_wrapping": true,
            "followup_options": [
              {
                "data": "author_id:76266718626",
                "demotion_control": {
                  "confirmation_body": "We won't suggest posts from nidhi.gondalia.",
                  "confirmation_icon": "eye-off-pano",
                  "confirmation_style": "bottomsheet",
                  "undo_style": "inline"
                },
                "id": "dislike_author",
                "show_icon": true,
                "style": null,
                "text": "Don't suggest posts from nidhi.gondalia"
              }
            ],
            "title": "Not interested",
            "title_style": "normal",
            "undo_style": "top_right"
          },
          "igbio_product": null,
          "hidden_likes_string_variant": -1,
          "is_social_ufi_disabled": false,
          "boost_unavailable_reason": null,
          "boost_unavailable_identifier": null,
          "boost_unavailable_reason_v2": null,
          "client_cache_key": "Mzg2ODA1MjgzMjY1MTQ3MzI4MQ==.3",
          "can_reply": false,
          "media_repost_count": 10,
          "media_attributions_data": [],
          "media_ui_attributions_data": [],
          "creator_product_link_infos": [],
          "can_view_more_preview_comments": false,
          "video_codec": "vp09.00.21.08.00.01.01.01.00",
          "mezql_token": "",
          "basel_encoding_timeout": 45,
          "has_tagged_users": false,
          "is_awaiting_distribution": false,
          "is_eligible_content_for_post_roll_ad": false,
          "is_cutout_sticker_allowed": true,
          "is_photo_comments_composer_enabled_for_author": false,
          "hide_view_all_comment_entrypoint": true,
          "has_liked": false,
          "is_organic_product_tagging_eligible": true,
          "view_state_item_type": 128,
          "top_likers": [],
          "video_sticker_locales": [],
          "is_paid_partnership": false,
          "is_in_profile_grid": false,
          "is_tagged_media_shared_to_viewer_profile_grid": false,
          "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
          "inventory_source": "recommended_clips_chaining_model",
          "integrity_review_decision": "pending",
          "has_delayed_metadata": false,
          "filter_type": 0,
          "deleted_reason": 0,
          "device_timestamp": 570308645880658,
          "is_reshare_of_text_post_app_media_in_ig": false,
          "timeline_pinned_user_ids": [],
          "is_open_to_public_submission": false,
          "profile_grid_control_enabled": false,
          "can_see_insights_as_brand": false,
          "media_reposter_bottomsheet_enabled": false,
          "coauthor_producer_can_see_organic_insights": false,
          "share_count_disabled": false,
          "is_visual_reply_commenter_notice_enabled": true,
          "should_request_ads": false,
          "subscribe_cta_visible": false,
          "sharing_friction_info": {
            "bloks_app_url": null,
            "sharing_friction_payload": null,
            "should_have_sharing_friction": false
          },
          "media_overlay_info": null,
          "media_notes": {
            "items": []
          },
          "fb_user_tags": {
            "in": []
          },
          "coauthor_producers": [],
          "crosspost_metadata": {
            "fb_downstream_use_xpost_metadata": {
              "downstream_use_xpost_deny_reason": "NONE"
            }
          },
          "cutout_sticker_info": [],
          "invited_coauthor_producers": [],
          "gen_ai_detection_method": {
            "detection_method": "NONE"
          },
          "floating_context_items": [],
          "comment_inform_treatment": {
            "should_have_inform_treatment": false,
            "text": "",
            "action_type": null,
            "url": null
          },
          "creative_config": {
            "face_effect_id": null,
            "capture_type": "clips_v2",
            "attribution_user": null,
            "gen_ai_tool_info": null,
            "creation_tool_info": [
              {
                "appearance_effect": 0,
                "camera_tool": 357,
                "color_filters": "",
                "duration_selector_seconds": 0,
                "magic_cut_start_time": 0,
                "magic_cut_end_time": 0,
                "speed_selector": 0,
                "timer_selector_seconds": 0
              }
            ],
            "effect_preview": null,
            "effect_configs": null
          },
          "fundraiser_tag": {
            "has_standalone_fundraiser": false
          },
          "caption": {
            "strong_id__": "18583100587014115",
            "pk": "18583100587014115",
            "bit_flags": 0,
            "content_type": "comment",
            "created_at": 1775330333,
            "created_at_utc": 1775330333,
            "did_report_as_spam": false,
            "is_covered": false,
            "is_ranked_comment": false,
            "media_id": 3868052832651473281,
            "private_reply_status": 0,
            "share_enabled": false,
            "status": "Active",
            "text": "lmk if yall wanna smile aswell\n\n(Kanye west, confident, reels,relatable)\n#confidence #selfobsessed #fypppppppppppppppppp…",
            "type": 1,
            "user": {
              "strong_id__": "76266718626",
              "id": "76266718626",
              "pk": 76266718626,
              "pk_id": "76266718626",
              "username": "nidhi.gondalia",
              "full_name": "nidhi",
              "is_private": false,
              "is_verified": false,
              "profile_pic_id": "3834704278708236999_76266718626",
              "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
              "fbid_v2": 17841476278803339,
              "is_unpublished": false
            },
            "user_id": 76266718626
          },
          "report_info": {
            "has_viewer_submitted_report": false
          },
          "music_metadata": null,
          "social_context": [],
          "meta_ai_suggested_prompts": [],
          "user": {
            "is_embeds_disabled": true,
            "id": "76266718626",
            "pk": 76266718626,
            "pk_id": "76266718626",
            "strong_id__": "76266718626",
            "fbid_v2": 17841476278803339,
            "profile_pic_id": "3834704278708236999_76266718626",
            "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
            "eligible_for_text_app_activation_badge": false,
            "interop_messaging_user_fbid": 17847215304542627,
            "username": "nidhi.gondalia",
            "full_name": "nidhi",
            "is_private": false,
            "is_unpublished": false,
            "is_verified": false,
            "is_ring_creator": false,
            "show_ring_award": false,
            "show_account_transparency_details": true,
            "transparency_product_enabled": false,
            "third_party_downloads_enabled": 1,
            "feed_post_reshare_disabled": false,
            "is_favorite": false,
            "account_badges": [],
            "account_type": 3,
            "has_anonymous_profile_picture": false,
            "latest_reel_media": 0,
            "fan_club_info": {
              "autosave_to_exclusive_highlight": null,
              "connected_member_count": null,
              "fan_club_id": null,
              "fan_club_name": null,
              "fan_consideration_page_revamp_eligiblity": null,
              "has_enough_subscribers_for_ssc": null,
              "is_fan_club_gifting_eligible": null,
              "is_fan_club_referral_eligible": null,
              "subscriber_count": null,
              "has_created_ssc": null,
              "is_free_trial_eligible": null,
              "largest_public_bc_id": null,
              "should_show_playlists_in_profile_tab": null
            },
            "user_activation_info": {}
          }
        }
      }
    ],
    "audio_page_reporting_id": "",
    "formatted_media_count": "151K reels",
    "music_canonical_id": "",
    "auto_created_reels_preview_metadata": [],
    "audio_page_segments": [],
    "metadata": {
      "additional_audio_info": null,
      "music_info": {
        "music_asset_info": {
          "allows_saving": false,
          "artist_id": "1972848463007781",
          "audio_asset_id": "378636729583809",
          "audio_cluster_id": "1218296241668996",
          "cover_artwork_thumbnail_uri": "https://scontent-lax7-1.cdninstagram.com/...",
          "cover_artwork_uri": "https://scontent-lax7-1.cdninstagram.com/...",
          "dark_message": null,
          "display_artist": "Kanye West",
          "duration_in_ms": 271600,
          "fast_start_progressive_download_url": "https://scontent-lax7-1.cdninstagram.com/...",
          "has_lyrics": true,
          "highlight_start_times_in_ms": [
            6500,
            55000,
            125500
          ],
          "id": "378636729583809",
          "ig_username": "ye",
          "is_eligible_for_audio_effects": false,
          "is_eligible_for_vinyl_sticker": true,
          "is_explicit": true,
          "licensed_music_subtype": "DEFAULT",
          "lyrics": {
            "phrases": [
              {
                "end_time_in_ms": 2703,
                "phrase": "La, la, la-la (yeah)",
                "start_time_in_ms": 290,
                "word_offsets": [
                  {
                    "end_index": 3,
                    "end_offset_ms": 333,
                    "start_index": 0,
                    "start_offset_ms": 0,
                    "trailing_space": true
                  }
                ]
              }
            ]
          },
          "reactive_audio_download_url": null,
          "sanitized_title": null,
          "song_monetization_info": "REVSHARE",
          "spotify_track_metadata": {
            "spotify_listen_uri": "https://open.spotify.com/track/0mEdbdeRFQwBhN4xfyIeUM?utm_source=instagram&utm_medium=listen",
            "spotify_track_id": "0mEdbdeRFQwBhN4xfyIeUM"
          },
          "subtitle": "",
          "title": "Can't Tell Me Nothing",
          "web_30s_preview_download_url": null
        },
        "music_canonical_id": 18149799391002144,
        "music_consumption_info": {
          "allow_media_creation_with_music": true,
          "audio_asset_start_time_in_ms": 0,
          "audio_filter_infos": [],
          "audio_muting_info": {
            "allow_audio_editing": false,
            "mute_audio": false,
            "mute_reason_str": "",
            "show_muted_audio_toast": false
          },
          "contains_lyrics": null,
          "derived_content_id": null,
          "display_labels": null,
          "formatted_clips_media_count": "151K reels",
          "ig_artist": {
            "full_name": "Ye",
            "id": "3949224551",
            "is_private": false,
            "is_verified": true,
            "pk": 3949224551,
            "pk_id": "3949224551",
            "profile_pic_id": "3559700844402622101_3949224551",
            "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
            "strong_id__": "3949224551",
            "username": "ye"
          },
          "is_bookmarked": false,
          "is_trending_in_clips": true,
          "overlap_duration_in_ms": 16939,
          "placeholder_profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
          "previous_trend_rank": null,
          "should_allow_music_editing": false,
          "should_mute_audio": false,
          "should_mute_audio_reason": "",
          "should_mute_audio_reason_type": null,
          "should_render_soundwave": false,
          "trend_rank": null,
          "user_notes": null,
          "related_audios": []
        }
      },
      "original_sound_info": null
    },
    "audio_ranking_info": {},
    "is_music_page_restricted": false,
    "available_tabs": [
      "clips"
    ],
    "media_count": {
      "clips_count": 151885,
      "photos_count": 0
    },
    "spotify_track_metadata": {
      "spotify_listen_uri": "https://open.spotify.com/track/0mEdbdeRFQwBhN4xfyIeUM?utm_source=instagram&utm_medium=listen",
      "spotify_track_id": "0mEdbdeRFQwBhN4xfyIeUM"
    },
    "paging_info": {
      "max_id": "GtaCxpPq1uOKrmuo9-T4yriIoWu2oO3Y28T9iWuU9-S44NjfjGuAyYKIhJ2f6GqK3Yuxs-zHj2uA0qe8uqe3lGvcz_6IrMHKlGuYitT4oNXwsGvq-5GprcSq…",
      "more_available": true
    },
    "status": "ok",
    "status_code": "200"
  },
  "next_page_id": "c0e4213e421042f9fb0f98ec49cc7d69c73c31d7fdcd11dbadf190aa122a6fba"
}
```

</details>

## Moved endpoints

These endpoints are documented on other pages now.

- <span id="get-v3medialikers"></span>[`/v3/media/likers`](media.md#get-v3medialikers) is on the Media endpoints (REST v2) page.
- <span id="get-v3fbsearchaccounts"></span>[`/v3/fbsearch/accounts`](search.md#get-v3fbsearchaccounts) is on the Search endpoints (REST v2) page.
- <span id="get-v3fbsearchtopsearch"></span>[`/v3/fbsearch/topsearch`](search.md#get-v3fbsearchtopsearch) is on the Search endpoints (REST v2) page.
- <span id="get-v3fbsearchreels"></span>[`/v3/fbsearch/reels`](search.md#get-v3fbsearchreels) is on the Search endpoints (REST v2) page.
- <span id="get-v3fbsearchplaces"></span>[`/v3/fbsearch/places`](search.md#get-v3fbsearchplaces) is on the Search endpoints (REST v2) page.

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v2-track){ target=_blank } with 100 free requests.
