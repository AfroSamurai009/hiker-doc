---
title: "User endpoints (REST v2)"
description: "Profiles by username or ID as Instagram returns them, following lists, reels, tagged posts, stories and highlights of a user."
---

# User endpoints (REST v2)

Profiles by username or ID as Instagram returns them, following lists, reels, tagged posts, stories and highlights of a user.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v2/user/by/username`](#get-v2userbyusername) | Profile by username, as Instagram's full JSON |
| [`/v2/user/stories`](#get-v2userstories) | Active stories of a user by user ID |
| [`/v2/user/by/id`](#get-v2userbyid) | Profile by user ID, as Instagram's full JSON |
| [`/v2/user/following`](#get-v2userfollowing) | Accounts a user follows, one page per call |
| [`/v2/user/clips`](#get-v2userclips) | Reels of a user, one page per call |
| [`/v2/user/stories/by/username`](#get-v2userstoriesbyusername) | Active stories of a user by username |
| [`/v2/user/tag/medias`](#get-v2usertagmedias) | Posts a user is tagged in, one page per call |
| [`/a2/user`](#get-a2user) | Profile by username from Instagram's legacy web API |
| [`/v2/user/highlights`](#get-v2userhighlights) | Story highlights of a user by user ID |
| [`/v2/user/highlights/by/username`](#get-v2userhighlightsbyusername) | Story highlights of a user by username |
| [`/v2/userstream/by/username`](#get-v2userstreambyusername) | Profile by username, in the streamed format of the Instagram app |
| [`/v2/userstream/by/id`](#get-v2userstreambyid) | Profile by user ID, in the streamed format of the Instagram app |
| [`/v2/user/suggested/profiles`](#get-v2usersuggestedprofiles) | Accounts Instagram suggests next to a profile |
| [`/v2/user/explore/businesses/by/id`](#get-v2userexplorebusinessesbyid) | Recommended accounts in the business category of a user |

## <span class="http-method">GET</span> `/v2/user/by/username` { #get-v2userbyusername .endpoint data-toc-label="/v2/user/by/username" }

Profile by username, as Instagram's full JSON.

Get user object by username (one request required). If speed is crucial, it's more efficient to use the by/id endpoint for quicker responses.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/by/username?username=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_by_username_v2(username="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/by/username",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"username": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/by/username?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_by_username_v2_user_by_username_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "user": {
    "strong_id__": "787132",
    "pk": 787132,
    "id": "787132",
    "full_name": "National Geographic",
    "username": "natgeo",
    "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
    "profile_pic_url": "https://scontent-mia3-2.cdninstagram.com/...",
    "is_opal_enabled": false,
    "eligible_for_text_app_activation_badge": false,
    "highlights_tray_type": "DEFAULT",
    "account_type": 2,
    "bio_links": [
      {
        "link_id": 17954981494900183,
        "url": "http://visitstore.bio/natgeo",
        "lynx_url": "https://l.instagram.com/?u=http%3A%2F%2Fvisitstore.bio%2Fnatgeo%3Futm_source%3Dig%26utm_medium%3Dsocial%26utm_content%3D…",
        "link_type": "external",
        "title": "",
        "media_type": "none",
        "image_url": "",
        "icon_url": "",
        "media_accent_color_hex": "",
        "is_pinned": false,
        "is_verified": false,
        "open_external_url_with_in_app_browser": true,
        "click_id": "PAZXh0bgNhZW0CMTEAc3J0YwZhcHBfaWQPNTY3MDY3MzQzMzUyNDI3AAGnkFSR1HCzqfbC6GnfijBlotC6FEwprEUO0Y6OKnEA_36a9EVKpBExF9Q-4rY_ae…",
        "creation_source": "NONE"
      }
    ],
    "is_call_to_action_enabled": false,
    "is_business": true,
    "biography_with_entities": {
      "raw_text": "Step into wonder and find your inner explorer with National Geographic 🌎",
      "entities": []
    },
    "show_shoppable_feed": false,
    "seller_shoppable_feed_type": "none",
    "is_profile_picture_expansion_enabled": true,
    "show_schools_badge": null,
    "text_post_app_badge_label": "natgeo",
    "text_post_new_post_count": 5,
    "text_post_app_joiner_number": 672534,
    "text_post_app_joiner_number_label": "672,534",
    "recon_features": {
      "enable_recon_cta": true
    },
    "media_count": 31529,
    "trial_clips_rate_limiting": {
      "warning_title": "You can share one more trial reel",
      "at_limit_title": "You've reached the limit",
      "warning_body": "You've almost reached the limit. Once you share this trial reel, you'll need to wait up to 24 hours to start using trial reels again.",
      "at_limit_body": "You've shared the maximum number of trial reels allowed within 24 hours. You can share this reel to everyone now as a re…",
      "count": 20
    },
    "is_prime_onboarding_account": false,
    "is_onboarding_account": false,
    "show_ring_award": false,
    "ring_creator_metadata": {},
    "is_verified": true,
    "is_ring_creator": false,
    "is_private": false,
    "birthday_today_visibility_for_viewer": "NOT_VISIBLE",
    "following_count": 193,
    "follower_count": 274988955,
    "fbid_v2": 17841400573960012,
    "pk_id": "787132",
    "feed_post_reshare_disabled": false,
    "has_ever_selected_topics": false,
    "has_nme_badge": false,
    "third_party_downloads_enabled": 2,
    "show_fb_link_on_profile": false,
    "show_fb_page_link_on_profile": false,
    "can_hide_category": true,
    "can_hide_public_contacts": true,
    "primary_profile_link_type": 0,
    "is_recon_ad_cta_on_profile_eligible_with_viewer": true,
    "current_catalog_id": null,
    "mini_shop_seller_onboarding_status": null,
    "ads_incentive_expiration_date": null,
    "ads_page_id": null,
    "ads_page_name": null,
    "account_category": "",
    "can_add_fb_group_link_on_profile": false,
    "can_use_affiliate_partnership_messaging_as_creator": false,
    "can_use_affiliate_partnership_messaging_as_brand": false,
    "has_gen_ai_personas_for_profile_banner": false,
    "has_guides": false,
    "highlight_reshare_disabled": false,
    "include_direct_blacklist_status": true,
    "is_direct_roll_call_enabled": true,
    "is_eligible_for_meta_verified_links_in_reels": false,
    "is_eligible_for_post_boost_mv_upsell": false,
    "is_meta_verified_related_accounts_display_enabled": false,
    "is_new_to_instagram": false,
    "is_profile_broadcast_sharing_enabled": true,
    "is_secondary_account_creation": false,
    "profile_type": 0,
    "is_coppa_enforced": false,
    "is_auto_confirm_enabled_for_all_reciprocal_follow_requests": false,
    "views_on_grid_status": "SHOW_VIEWS_ON_GRID",
    "is_bestie": false,
    "latest_reel_media": 1775659002,
    "latest_besties_reel_media": 0,
    "account_badges": [],
    "has_highlight_reels": true,
    "is_creator_agent_enabled": false,
    "interop_messaging_user_fbid": 113671860027320,
    "profile_pic_id": "3865702555259028436_787132",
    "has_anonymous_profile_picture": false,
    "fan_club_info": {
      "autosave_to_exclusive_highlight": null,
      "connected_member_count": null,
      "fan_club_id": null,
      "fan_club_name": null,
      "has_created_ssc": null,
      "has_enough_subscribers_for_ssc": null,
      "is_fan_club_gifting_eligible": null,
      "is_fan_club_referral_eligible": null,
      "is_free_trial_eligible": null,
      "largest_public_bc_id": null,
      "subscriber_count": null,
      "should_show_playlists_in_profile_tab": null,
      "fan_consideration_page_revamp_eligiblity": null
    },
    "hd_profile_pic_url_info": {
      "height": 1080,
      "url": "https://scontent-mia3-2.cdninstagram.com/...",
      "width": 1080
    },
    "hd_profile_pic_versions": [
      {
        "height": 320,
        "url": "https://scontent-mia3-2.cdninstagram.com/...",
        "width": 320
      }
    ],
    "is_active_on_text_post_app": true,
    "is_cannes": false,
    "is_facebook_onboarded_charity": false,
    "is_favorite": false,
    "merchant_checkout_style": "none",
    "show_account_transparency_details": true,
    "transparency_product_enabled": false,
    "text_app_last_visited_time": null,
    "is_eligible_for_slide": false,
    "live_subscription_status": "default",
    "business_contact_method": "UNKNOWN",
    "category_id": "0",
    "city_id": "0",
    "city_name": "",
    "direct_messaging": "UNKNOWN",
    "instagram_location_id": "",
    "page_id": null,
    "public_email": "",
    "public_phone_country_code": "",
    "public_phone_number": "",
    "should_show_category": false,
    "should_show_public_contacts": true,
    "zip": "",
    "contact_phone_number": "",
    "has_music_on_profile": false,
    "has_videos": true,
    "has_views_fetching": true,
    "is_category_tappable": false,
    "is_eligible_for_creator_product_links": false,
    "is_eligible_for_lead_center": true,
    "is_eligible_for_schools_search_upsell": false,
    "is_eligible_for_smb_support_flow": true,
    "lead_details_app_id": "com.bloks.www.ig.smb.lead_gen.subpage",
    "num_of_admined_pages": null,
    "page_name": "National Geographic",
    "professional_conversion_suggested_account_type": 3,
    "profile_context": "",
    "smb_support_partner": null,
    "show_all_highlights_as_selected_in_management_screen": false,
    "trial_clips_enabled": false,
    "enable_add_school_in_edit_profile": false,
    "shopping_post_onboard_nux_type": null,
    "fb_page_call_to_action_id": "",
    "address_street": "",
    "is_profile_audio_call_enabled": false,
    "displayed_action_button_partner": null,
    "smb_delivery_partner": null,
    "smb_support_delivery_partner": null,
    "displayed_action_button_type": null,
    "category": "",
    "external_lynx_url": "https://l.instagram.com/?u=http%3A%2F%2Fvisitstore.bio%2Fnatgeo%3Futm_source%3Dig%26utm_medium%3Dsocial%26utm_content%3D…",
    "external_url": "http://visitstore.bio/natgeo",
    "active_standalone_fundraisers": {
      "total_count": 0,
      "fundraisers": []
    },
    "additional_business_addresses": [],
    "allow_manage_memorialization": false,
    "auto_expand_chaining": false,
    "avatar_status": {
      "has_avatar": false
    },
    "broadcast_chat_preference_status": {
      "json_response": "{\"status\":\"ok\",\"status_code\":\"200\",\"is_broadcast_chat_creator\":true,\"notification_setting_type\":2}",
      "is_broadcast_chat_creator": true,
      "notification_setting_type": 2
    },
    "can_use_branded_content_discovery_as_brand": false,
    "can_use_branded_content_discovery_as_creator": false,
    "can_use_paid_partnership_messaging_as_creator": false,
    "chaining_upsell_cards": [],
    "charity_profile_fundraiser_info": {
      "pk": 787132,
      "has_active_fundraiser": false,
      "is_facebook_onboarded_charity": false,
      "consumption_sheet_config": {
        "can_viewer_donate": false,
        "currency": null,
        "donation_disabled_message": null,
        "donation_url": null,
        "has_viewer_donated": null,
        "privacy_disclaimer": null,
        "profile_fundraiser_id": null,
        "you_donated_message": null,
        "donation_amount_config": {
          "default_selected_donation_value": null,
          "donation_amount_selector_values": [],
          "maximum_donation_amount": null,
          "minimum_donation_amount": null,
          "prefill_amount": null,
          "user_currency": null
        }
      }
    },
    "creator_shopping_info": {
      "linked_merchant_accounts": []
    },
    "follow_friction_type": 0,
    "has_active_charity_business_profile_fundraiser": false,
    "has_chaining": true,
    "has_collab_collections": false,
    "has_exclusive_feed_content": false,
    "instagram_pk": "787132",
    "is_profile_search_enabled": false,
    "is_eligible_for_diverse_owned_business_info": false,
    "is_eligible_for_meta_verified_links_in_post": false,
    "is_eligible_for_meta_verified_enhanced_link_sheet": false,
    "is_eligible_for_meta_verified_enhanced_link_sheet_consumption": false,
    "is_eligible_for_meta_verified_multiple_addresses_creation": false,
    "is_eligible_for_meta_verified_multiple_addresses_consumption": false,
    "is_eligible_for_meta_verified_related_accounts": false,
    "meta_verified_related_accounts_count": 0,
    "is_eligible_to_display_diverse_owned_business_info": false,
    "is_eligible_to_host_profile_reels_ads": false,
    "is_favorite_for_clips": false,
    "is_favorite_for_highlights": false,
    "is_in_canada": false,
    "is_interest_account": true,
    "is_memorialized": false,
    "is_potential_business": false,
    "is_regulated_news_in_viewer_location": false,
    "is_remix_setting_enabled_for_posts": true,
    "is_remix_setting_enabled_for_reels": true,
    "is_regulated_c18": false,
    "profile_overlay_info": {
      "overlay_format": "NONE",
      "bloks_payload": null
    },
    "is_stories_teaser_muted": false,
    "is_supervision_features_enabled": false,
    "is_whatsapp_linked": false,
    "mutual_followers_count": 0,
    "nametag": {
      "available_theme_colors": [
        -1,
        7747834,
        13828293
      ],
      "background_image_url": "",
      "emoji": "😀",
      "emoji_color": 0,
      "gradient": 2,
      "is_background_image_blurred": false,
      "mode": 0,
      "selected_theme_color": -1,
      "selfie_sticker": 0,
      "selfie_url": "",
      "theme_color": {
        "available_theme_colors": [
          {
            "display_label": "Default",
            "int_value": -1
          }
        ],
        "selected_theme_color": {
          "display_label": "Default",
          "int_value": -1
        }
      }
    },
    "not_meta_verified_friction_info": {
      "label_friction_content": "Not Meta Verified",
      "is_eligible_for_label_friction": false
    },
    "open_external_url_with_in_app_browser": true,
    "pinned_channels_info": {
      "has_public_channels": false,
      "pinned_channels_list": []
    },
    "profile_context_facepile_users": [],
    "profile_context_links_with_user_ids": [],
    "profile_pic_genai_tool_info": [],
    "pronouns": [],
    "relevant_news_regulation_locations": [],
    "remove_message_entrypoint": false,
    "request_contact_enabled": false,
    "show_blue_badge_on_main_profile": true,
    "show_ig_app_switcher_badge": true,
    "disable_profile_shop_cta": false,
    "show_text_post_app_badge": true,
    "show_text_post_app_switcher_badge": true,
    "spam_follower_setting_enabled": true,
    "total_ar_effects": 0,
    "total_clips_count": 1,
    "upcoming_events": [],
    "whatsapp_number": "",
    "recs_from_friends": {
      "enable_recs_from_friends": false,
      "recs_from_friends_entry_point_type": "banner"
    },
    "adjusted_banners_order": [],
    "has_visible_media_notes": true,
    "is_open_to_collab": false,
    "is_daily_limit_blocking": false,
    "threads_profile_glyph_url": "barcelona://user?username=natgeo&xmt=AQF0KHM_Z05WaAHrbXBIh4vKnd3XqMmqQeE__OOluggOS2k",
    "is_oregon_custom_gender_consented": false,
    "profile_reels_sorting_eligibility": "CHECK_VIEWER_QE",
    "nonpro_can_maybe_see_profile_hypercard": false,
    "should_show_tagged_tab": true,
    "posts_subscription_status": "default",
    "reels_subscription_status": "default",
    "stories_subscription_status": "default",
    "is_profile_wa_calling_enabled": false,
    "wa_calling_option_for_wa_linked": 0,
    "wa_calling_option_for_legacy_num": 0,
    "is_eligible_for_meta_verified_ig_self_profile_not_verified_badge": false,
    "has_private_collections": true,
    "is_guardian_r_account_cannes_pair": false,
    "can_see_support_inbox": null,
    "has_fan_club_subscriptions": false,
    "show_wa_link_on_profile": false,
    "meta_verified_benefits_info": {
      "active_meta_verified_benefits": [],
      "is_eligible_for_meta_verified_content_protection": false,
      "is_eligible_for_ig_meta_verified_label": false
    },
    "existing_user_age_collection_enabled": true,
    "has_public_tab_threads": true,
    "is_eligible_for_meta_verified_label": true,
    "is_favorite_for_stories": false,
    "is_parenting_account": false,
    "show_post_insights_entry_point": true,
    "short_drama_creator": null,
    "short_drama_series_playlist_id": null,
    "short_drama_series_episode_count": null,
    "short_drama_series_seed_media_id": null,
    "short_drama_series_title": null,
    "short_drama_role": "NONE",
    "short_drama_series_profiles": [],
    "short_drama_producer_account": null,
    "moonshot_joiner_number": null,
    "is_creator_marketplace_badge_visible": false,
    "creator_marketplace_accounts_reached_metric": null,
    "school_affiliated_account_viewer_status": null,
    "qa_freeform_banner": null,
    "qa_freeform_banner_available_prompts": [
      {
        "prompt": "CURRENT_OBSESSION",
        "display_text": "Current obsession"
      }
    ],
    "qa_freeform_banner_transparency": "The banner is visible to everyone on and off Instagram.",
    "can_message_pinned_carrera_interest_owner": true
  },
  "status": "ok"
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/stories` { #get-v2userstories .endpoint data-toc-label="/v2/user/stories" }

Active stories of a user by user ID.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `force` | boolean | No | Skip account privacy check |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/stories?user_id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_stories_v2(user_id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/stories",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/stories?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_stories_v2_user_stories_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "broadcast": null,
  "reel": {
    "id": 787132,
    "strong_id__": "787132",
    "latest_reel_media": 1775659002,
    "seen": 0,
    "can_reply": false,
    "can_gif_quick_reply": true,
    "can_reshare": true,
    "reel_type": "user_reel",
    "ad_expiry_timestamp_in_millis": null,
    "is_cta_sticker_available": null,
    "should_treat_link_sticker_as_cta": null,
    "pool_refresh_ttl_in_sec": null,
    "can_react_with_avatar": false,
    "prefetch_count": 0,
    "expiring_at": 1775745402,
    "user": {
      "strong_id__": "787132",
      "pk": 787132,
      "pk_id": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "is_private": false,
      "is_ring_creator": false,
      "show_ring_award": false,
      "is_verified": true,
      "profile_pic_id": "3865702555259028436_787132",
      "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
      "interop_messaging_user_fbid": 113671860027320,
      "is_creator_agent_enabled": false,
      "transparency_product_enabled": false,
      "is_screenshot_blocking_enabled": false
    },
    "items": [
      {
        "strong_id__": "3870828041672894129_787132",
        "id": "3870828041672894129_787132",
        "expiring_at": 1775745075,
        "pk": 3870828041672894129,
        "is_visual_reply_commenter_notice_enabled": true,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_reel_media": true,
        "fbid": 18311197711278628,
        "mezql_token": "",
        "should_request_ads": false,
        "is_terminal_video_segment": false,
        "integrity_review_decision": "pending",
        "client_cache_key": "Mzg3MDgyODA0MTY3Mjg5NDEyOQ==.3",
        "has_privately_liked": false,
        "user": {
          "strong_id__": "787132",
          "id": "787132",
          "pk": 787132,
          "fbid_v2": 17841400573960012,
          "pk_id": "787132",
          "eligible_for_text_app_activation_badge": false,
          "account_type": 2,
          "is_private": false,
          "account_badges": [],
          "full_name": "National Geographic",
          "is_verified": true,
          "profile_pic_id": "3865702555259028436_787132",
          "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
          "username": "natgeo",
          "user_activation_info": {}
        },
        "shop_routing_user_id": null,
        "subscribe_cta_visible": false,
        "commenting_disabled_for_viewer": true,
        "hide_view_all_comment_entrypoint": false,
        "caption": null,
        "is_dash_eligible": 1,
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "number_of_qualities": 8,
        "video_versions": [
          {
            "bandwidth": 1746448,
            "height": 1280,
            "id": "26262506683371587v",
            "type": 101,
            "url": "https://scontent-iad6-1.cdninstagram.com/...",
            "url_expiration_timestamp_us": null,
            "width": 720,
            "fallback": null
          }
        ],
        "video_duration": 14.965999603271484,
        "has_audio": true,
        "can_see_insights_as_brand": false,
        "media_type": 2,
        "original_media_type": 2,
        "fundraiser_tag": {
          "has_standalone_fundraiser": false
        },
        "sharing_friction_info": {
          "bloks_app_url": null,
          "should_have_sharing_friction": false,
          "sharing_friction_payload": null
        },
        "has_translation": false,
        "sponsor_tags": [
          {
            "permission": false,
            "sponsor_id": null,
            "username": null,
            "is_pending": false,
            "sponsor": {
              "strong_id__": "304662892",
              "pk": 304662892,
              "pk_id": "304662892",
              "id": "304662892",
              "username": "prada",
              "full_name": "Prada",
              "is_private": false,
              "is_verified": true,
              "profile_pic_id": "3256058276699330356_304662892",
              "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
              "is_unpublished": false,
              "follower_count": 34037491
            }
          }
        ],
        "coauthor_producers": [],
        "media_overlay_info": null,
        "profile_grid_control_enabled": false,
        "image_versions2": {
          "candidates": [
            {
              "estimated_scans_sizes": [
                3902,
                7804,
                11707
              ],
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-iad6-1.cdninstagram.com/...",
              "width": 640,
              "is_spatial_image": false
            }
          ]
        },
        "original_width": 1080,
        "original_height": 1920,
        "is_paid_partnership": true,
        "music_metadata": null,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiZGMyMmU0YTE2ZjQ2NGViOGI5ZGI5MDgzZTEzMDdk…",
        "ig_media_sharing_disabled": false,
        "crosspost_metadata": {
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boost_unavailable_reason_v2": null,
        "creative_config": null,
        "cutout_sticker_info": [],
        "can_hype": false,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "has_high_risk_gen_ai_inform_treatment": false,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
        "is_open_to_public_submission": false,
        "media_attributions_data": [],
        "taken_at": 1775658675,
        "product_type": "story",
        "has_liked": false,
        "can_viewer_save": false,
        "is_organic_product_tagging_eligible": true,
        "device_timestamp": 1775658676503732,
        "code": "DW38ZhqiKax",
        "caption_is_edited": false,
        "original_media_has_visual_reply_media": false,
        "is_quicksnap_recap": false,
        "deleted_reason": 0,
        "is_story_image_with_music": false,
        "filter_type": 0,
        "archive_story_deletion_ts": 0,
        "can_send_prompt": false,
        "is_arirang_prize": false,
        "is_first_take": false,
        "is_from_ayt_clips_inspiration": false,
        "is_from_discovery_surface": false,
        "is_rollcall_v2": false,
        "supports_reel_reactions": true,
        "is_photo_mash_story": false,
        "can_reshare": true,
        "can_reply": false,
        "can_mention_back": false,
        "can_play_spotify_audio": false,
        "is_superlative": false,
        "show_one_tap_fb_share_tooltip": true,
        "can_mention_share": false,
        "is_viewer_mentioned": false,
        "wearables_creator_tools_info": [],
        "wearable_shared_media_resolutions": [],
        "reel_mentions": [
          {
            "end_time_ms": 86400.0,
            "height": 0.0,
            "id": "1517189826474103",
            "is_fb_sticker": 0,
            "is_hidden": 0,
            "is_pinned": 0,
            "is_sticker": 1,
            "rotation": 0.0,
            "start_time_ms": 0.0,
            "width": 0.0,
            "x": 0.0,
            "y": 0.0,
            "z": 0,
            "user": {
              "strong_id__": "304662892",
              "id": "304662892",
              "pk": 304662892,
              "pk_id": "304662892",
              "username": "prada",
              "full_name": "Prada",
              "is_private": false,
              "is_verified": true,
              "profile_pic_id": "3256058276699330356_304662892",
              "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/..."
            }
          }
        ]
      }
    ],
    "is_nux": false,
    "has_besties_media": false,
    "media_count": 7,
    "media_ids": [
      3870828041672894129,
      3870828324352170239,
      3870828687528621445
    ],
    "has_fan_club_media": false,
    "show_fan_club_stories_teaser": false,
    "is_cacheable": true,
    "disabled_reply_types": [
      "story_remix_reply",
      "story_selfie_reply",
      "story_voice_reply"
    ],
    "is_archived": false,
    "show_expiration_tray_signal": false
  },
  "unviewable_authors_info": null,
  "status": "ok"
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/by/id` { #get-v2userbyid .endpoint data-toc-label="/v2/user/by/id" }

Profile by user ID, as Instagram's full JSON.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | User ID (`pk`), for example `787132` |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/by/id?id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_by_id_v2(id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "787132"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/by/id?id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_by_id_v2_user_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "user": {
    "strong_id__": "787132",
    "pk": 787132,
    "id": "787132",
    "full_name": "National Geographic",
    "username": "natgeo",
    "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
    "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
    "is_opal_enabled": false,
    "eligible_for_text_app_activation_badge": false,
    "highlights_tray_type": "DEFAULT",
    "account_type": 2,
    "bio_links": [
      {
        "link_id": 17954981494900183,
        "url": "http://visitstore.bio/natgeo",
        "lynx_url": "https://l.instagram.com/?u=http%3A%2F%2Fvisitstore.bio%2Fnatgeo%3Futm_source%3Dig%26utm_medium%3Dsocial%26utm_content%3D…",
        "link_type": "external",
        "title": "",
        "media_type": "none",
        "image_url": "",
        "icon_url": "",
        "media_accent_color_hex": "",
        "is_pinned": false,
        "is_verified": false,
        "open_external_url_with_in_app_browser": true,
        "click_id": "PAZXh0bgNhZW0CMTEAc3J0YwZhcHBfaWQPNTY3MDY3MzQzMzUyNDI3AAGne6enmrLohWZZw33KD8LdiuCUPVmQzGYwWJQl5pyZ9SQ-ycDh1ljIFltVsT4_ae…",
        "creation_source": "NONE"
      }
    ],
    "is_call_to_action_enabled": false,
    "is_business": true,
    "biography_with_entities": {
      "raw_text": "Step into wonder and find your inner explorer with National Geographic 🌎",
      "entities": []
    },
    "show_shoppable_feed": false,
    "seller_shoppable_feed_type": "none",
    "is_profile_picture_expansion_enabled": true,
    "show_schools_badge": null,
    "text_post_app_badge_label": "natgeo",
    "text_post_new_post_count": 5,
    "text_post_app_joiner_number": 672534,
    "text_post_app_joiner_number_label": "672,534",
    "recon_features": {
      "enable_recon_cta": true
    },
    "media_count": 31529,
    "trial_clips_rate_limiting": {
      "warning_title": "You can share one more trial reel",
      "at_limit_title": "You've reached the limit",
      "warning_body": "You've almost reached the limit. Once you share this trial reel, you'll need to wait up to 24 hours to start using trial reels again.",
      "at_limit_body": "You've shared the maximum number of trial reels allowed within 24 hours. You can share this reel to everyone now as a re…",
      "count": 20
    },
    "is_prime_onboarding_account": false,
    "is_onboarding_account": false,
    "show_ring_award": false,
    "ring_creator_metadata": {},
    "is_verified": true,
    "is_ring_creator": false,
    "is_private": false,
    "birthday_today_visibility_for_viewer": "NOT_VISIBLE",
    "following_count": 193,
    "follower_count": 274988955,
    "fbid_v2": 17841400573960012,
    "pk_id": "787132",
    "feed_post_reshare_disabled": false,
    "has_ever_selected_topics": false,
    "has_nme_badge": false,
    "third_party_downloads_enabled": 2,
    "show_fb_link_on_profile": false,
    "show_fb_page_link_on_profile": false,
    "can_hide_category": true,
    "can_hide_public_contacts": true,
    "primary_profile_link_type": 0,
    "is_recon_ad_cta_on_profile_eligible_with_viewer": true,
    "current_catalog_id": null,
    "mini_shop_seller_onboarding_status": null,
    "ads_incentive_expiration_date": null,
    "ads_page_id": null,
    "ads_page_name": null,
    "account_category": "",
    "can_add_fb_group_link_on_profile": false,
    "can_use_affiliate_partnership_messaging_as_creator": false,
    "can_use_affiliate_partnership_messaging_as_brand": false,
    "has_gen_ai_personas_for_profile_banner": false,
    "has_guides": false,
    "highlight_reshare_disabled": false,
    "include_direct_blacklist_status": true,
    "is_direct_roll_call_enabled": true,
    "is_eligible_for_meta_verified_links_in_reels": false,
    "is_eligible_for_post_boost_mv_upsell": false,
    "is_meta_verified_related_accounts_display_enabled": false,
    "is_new_to_instagram": false,
    "is_profile_broadcast_sharing_enabled": true,
    "is_secondary_account_creation": false,
    "profile_type": 0,
    "is_coppa_enforced": false,
    "is_auto_confirm_enabled_for_all_reciprocal_follow_requests": false,
    "views_on_grid_status": "SHOW_VIEWS_ON_GRID",
    "is_bestie": false,
    "latest_reel_media": 1775659002,
    "latest_besties_reel_media": 0,
    "account_badges": [],
    "has_highlight_reels": true,
    "is_creator_agent_enabled": false,
    "interop_messaging_user_fbid": 113671860027320,
    "profile_pic_id": "3865702555259028436_787132",
    "has_anonymous_profile_picture": false,
    "fan_club_info": {
      "autosave_to_exclusive_highlight": null,
      "connected_member_count": null,
      "fan_club_id": null,
      "fan_club_name": null,
      "has_created_ssc": null,
      "has_enough_subscribers_for_ssc": null,
      "is_fan_club_gifting_eligible": null,
      "is_fan_club_referral_eligible": null,
      "is_free_trial_eligible": null,
      "largest_public_bc_id": null,
      "subscriber_count": null,
      "should_show_playlists_in_profile_tab": null,
      "fan_consideration_page_revamp_eligiblity": null
    },
    "hd_profile_pic_url_info": {
      "height": 1080,
      "url": "https://scontent-lga3-2.cdninstagram.com/...",
      "width": 1080
    },
    "hd_profile_pic_versions": [
      {
        "height": 320,
        "url": "https://scontent-lga3-2.cdninstagram.com/...",
        "width": 320
      }
    ],
    "is_active_on_text_post_app": true,
    "is_cannes": false,
    "is_facebook_onboarded_charity": false,
    "is_favorite": false,
    "merchant_checkout_style": "none",
    "show_account_transparency_details": true,
    "transparency_product_enabled": false,
    "text_app_last_visited_time": null,
    "is_eligible_for_slide": false,
    "live_subscription_status": "default",
    "business_contact_method": "UNKNOWN",
    "category_id": "0",
    "city_id": "0",
    "city_name": "",
    "direct_messaging": "UNKNOWN",
    "instagram_location_id": "",
    "page_id": null,
    "public_email": "",
    "public_phone_country_code": "",
    "public_phone_number": "",
    "should_show_category": false,
    "should_show_public_contacts": true,
    "zip": "",
    "contact_phone_number": "",
    "has_music_on_profile": false,
    "has_videos": true,
    "has_views_fetching": true,
    "is_category_tappable": false,
    "is_eligible_for_creator_product_links": false,
    "is_eligible_for_lead_center": true,
    "is_eligible_for_schools_search_upsell": false,
    "is_eligible_for_smb_support_flow": true,
    "lead_details_app_id": "com.bloks.www.ig.smb.lead_gen.subpage",
    "num_of_admined_pages": null,
    "page_name": "National Geographic",
    "professional_conversion_suggested_account_type": 3,
    "profile_context": "",
    "smb_support_partner": null,
    "show_all_highlights_as_selected_in_management_screen": false,
    "trial_clips_enabled": false,
    "enable_add_school_in_edit_profile": false,
    "shopping_post_onboard_nux_type": null,
    "fb_page_call_to_action_id": "",
    "address_street": "",
    "is_profile_audio_call_enabled": false,
    "displayed_action_button_partner": null,
    "smb_delivery_partner": null,
    "smb_support_delivery_partner": null,
    "displayed_action_button_type": null,
    "category": "",
    "external_lynx_url": "https://l.instagram.com/?u=http%3A%2F%2Fvisitstore.bio%2Fnatgeo%3Futm_source%3Dig%26utm_medium%3Dsocial%26utm_content%3D…",
    "external_url": "http://visitstore.bio/natgeo",
    "active_standalone_fundraisers": {
      "total_count": 0,
      "fundraisers": []
    },
    "additional_business_addresses": [],
    "allow_manage_memorialization": false,
    "auto_expand_chaining": false,
    "avatar_status": {
      "has_avatar": false
    },
    "broadcast_chat_preference_status": {
      "json_response": "{\"status\":\"ok\",\"status_code\":\"200\",\"is_broadcast_chat_creator\":true,\"notification_setting_type\":2}",
      "is_broadcast_chat_creator": true,
      "notification_setting_type": 2
    },
    "can_use_branded_content_discovery_as_brand": false,
    "can_use_branded_content_discovery_as_creator": false,
    "can_use_paid_partnership_messaging_as_creator": false,
    "chaining_upsell_cards": [],
    "charity_profile_fundraiser_info": {
      "pk": 787132,
      "has_active_fundraiser": false,
      "is_facebook_onboarded_charity": false,
      "consumption_sheet_config": {
        "can_viewer_donate": false,
        "currency": null,
        "donation_disabled_message": null,
        "donation_url": null,
        "has_viewer_donated": null,
        "privacy_disclaimer": null,
        "profile_fundraiser_id": null,
        "you_donated_message": null,
        "donation_amount_config": {
          "default_selected_donation_value": null,
          "donation_amount_selector_values": [],
          "maximum_donation_amount": null,
          "minimum_donation_amount": null,
          "prefill_amount": null,
          "user_currency": null
        }
      }
    },
    "creator_shopping_info": {
      "linked_merchant_accounts": []
    },
    "follow_friction_type": 0,
    "has_active_charity_business_profile_fundraiser": false,
    "has_chaining": true,
    "has_collab_collections": false,
    "has_exclusive_feed_content": false,
    "instagram_pk": "787132",
    "is_profile_search_enabled": false,
    "is_eligible_for_diverse_owned_business_info": false,
    "is_eligible_for_meta_verified_links_in_post": false,
    "is_eligible_for_meta_verified_enhanced_link_sheet": false,
    "is_eligible_for_meta_verified_enhanced_link_sheet_consumption": false,
    "is_eligible_for_meta_verified_multiple_addresses_creation": false,
    "is_eligible_for_meta_verified_multiple_addresses_consumption": false,
    "is_eligible_for_meta_verified_related_accounts": false,
    "meta_verified_related_accounts_count": 0,
    "is_eligible_to_display_diverse_owned_business_info": false,
    "is_eligible_to_host_profile_reels_ads": false,
    "is_favorite_for_clips": false,
    "is_favorite_for_highlights": false,
    "is_in_canada": false,
    "is_interest_account": true,
    "is_memorialized": false,
    "is_potential_business": false,
    "is_regulated_news_in_viewer_location": false,
    "is_remix_setting_enabled_for_posts": true,
    "is_remix_setting_enabled_for_reels": true,
    "is_regulated_c18": false,
    "profile_overlay_info": {
      "overlay_format": "NONE",
      "bloks_payload": null
    },
    "is_stories_teaser_muted": false,
    "is_supervision_features_enabled": false,
    "is_whatsapp_linked": false,
    "mutual_followers_count": 0,
    "nametag": {
      "available_theme_colors": [
        -1,
        7747834,
        13828293
      ],
      "background_image_url": "",
      "emoji": "😀",
      "emoji_color": 0,
      "gradient": 2,
      "is_background_image_blurred": false,
      "mode": 0,
      "selected_theme_color": -1,
      "selfie_sticker": 0,
      "selfie_url": "",
      "theme_color": {
        "available_theme_colors": [
          {
            "display_label": "Default",
            "int_value": -1
          }
        ],
        "selected_theme_color": {
          "display_label": "Default",
          "int_value": -1
        }
      }
    },
    "not_meta_verified_friction_info": {
      "label_friction_content": "Not Meta Verified",
      "is_eligible_for_label_friction": false
    },
    "open_external_url_with_in_app_browser": true,
    "pinned_channels_info": {
      "has_public_channels": false,
      "pinned_channels_list": []
    },
    "profile_context_facepile_users": [],
    "profile_context_links_with_user_ids": [],
    "profile_pic_genai_tool_info": [],
    "pronouns": [],
    "relevant_news_regulation_locations": [],
    "remove_message_entrypoint": false,
    "request_contact_enabled": false,
    "show_blue_badge_on_main_profile": true,
    "show_ig_app_switcher_badge": true,
    "disable_profile_shop_cta": false,
    "show_text_post_app_badge": true,
    "show_text_post_app_switcher_badge": true,
    "spam_follower_setting_enabled": true,
    "total_ar_effects": 0,
    "total_clips_count": 1,
    "upcoming_events": [],
    "whatsapp_number": "",
    "recs_from_friends": {
      "enable_recs_from_friends": false,
      "recs_from_friends_entry_point_type": "banner"
    },
    "adjusted_banners_order": [],
    "has_visible_media_notes": true,
    "is_open_to_collab": false,
    "is_daily_limit_blocking": false,
    "threads_profile_glyph_url": "barcelona://user?username=natgeo&xmt=AQF05Pqewu4p0_W0p6g7mG0u2F5NeB8YbWSFBkLdotMO33E",
    "is_oregon_custom_gender_consented": false,
    "profile_reels_sorting_eligibility": "DISABLED",
    "nonpro_can_maybe_see_profile_hypercard": false,
    "should_show_tagged_tab": true,
    "posts_subscription_status": "default",
    "reels_subscription_status": "default",
    "stories_subscription_status": "default",
    "is_profile_wa_calling_enabled": false,
    "wa_calling_option_for_wa_linked": 0,
    "wa_calling_option_for_legacy_num": 0,
    "is_eligible_for_meta_verified_ig_self_profile_not_verified_badge": false,
    "has_private_collections": true,
    "is_guardian_r_account_cannes_pair": false,
    "can_see_support_inbox": null,
    "has_fan_club_subscriptions": false,
    "show_wa_link_on_profile": false,
    "meta_verified_benefits_info": {
      "active_meta_verified_benefits": [],
      "is_eligible_for_meta_verified_content_protection": false,
      "is_eligible_for_ig_meta_verified_label": false
    },
    "existing_user_age_collection_enabled": true,
    "has_public_tab_threads": true,
    "is_eligible_for_meta_verified_label": true,
    "is_favorite_for_stories": false,
    "is_parenting_account": false,
    "show_post_insights_entry_point": true,
    "short_drama_creator": null,
    "short_drama_series_playlist_id": null,
    "short_drama_series_episode_count": null,
    "short_drama_series_seed_media_id": null,
    "short_drama_series_title": null,
    "short_drama_role": "NONE",
    "short_drama_series_profiles": [],
    "short_drama_producer_account": null,
    "moonshot_joiner_number": null,
    "is_creator_marketplace_badge_visible": false,
    "creator_marketplace_accounts_reached_metric": null,
    "school_affiliated_account_viewer_status": null,
    "qa_freeform_banner": null,
    "qa_freeform_banner_available_prompts": [
      {
        "prompt": "CURRENT_OBSESSION",
        "display_text": "Current obsession"
      }
    ],
    "qa_freeform_banner_transparency": "The banner is visible to everyone on and off Instagram.",
    "can_message_pinned_carrera_interest_owner": true
  },
  "status": "ok"
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/following` { #get-v2userfollowing .endpoint data-toc-label="/v2/user/following" }

Accounts a user follows, one page per call.

Get a user following (one request required). Prefer [`/g2/user/following`](../gql/index.md#get-g2userfollowing)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | No | Id of user account |
| `page_id` | string | No | Use value of field `next_page_id` from response for getting next page. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/following?user_id=787132"
    # Next page: add page_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_following_v2(user_id="787132")
    # Next page: cl.user_following_v2(user_id="787132", page_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/following",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/following?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_following_v2_user_following_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "strong_id__": "14331657700",
        "pk": "14331657700",
        "pk_id": "14331657700",
        "id": "14331657700",
        "fbid_v2": 17841414211021457,
        "third_party_downloads_enabled": 1,
        "profile_pic_id": "2073867961613189688_14331657700",
        "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
        "is_verified": false,
        "username": "natgeomagjp",
        "full_name": "ナショナルジオグラフィック日本版",
        "is_private": false,
        "has_anonymous_profile_picture": false,
        "account_badges": [],
        "latest_reel_media": 0,
        "is_favorite": false
      },
      {
        "strong_id__": "8958735",
        "pk": "8958735",
        "pk_id": "8958735",
        "id": "8958735",
        "fbid_v2": 17841401882050139,
        "third_party_downloads_enabled": 2,
        "profile_pic_id": "3354861487016662033_8958735",
        "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
        "is_verified": true,
        "username": "christiehemmklok",
        "full_name": "Christie Hemm Klok",
        "is_private": false,
        "has_anonymous_profile_picture": false,
        "account_badges": [],
        "latest_reel_media": 0,
        "is_favorite": false
      },
      {
        "strong_id__": "2558720332",
        "pk": "2558720332",
        "pk_id": "2558720332",
        "id": "2558720332",
        "fbid_v2": 17841402409979840,
        "third_party_downloads_enabled": 1,
        "profile_pic_id": "3358229400727377822_2558720332",
        "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
        "is_verified": true,
        "username": "natgeouk",
        "full_name": "National Geographic UK",
        "is_private": false,
        "has_anonymous_profile_picture": false,
        "account_badges": [],
        "latest_reel_media": 0,
        "is_favorite": false
      }
    ],
    "big_list": true,
    "page_size": 25,
    "next_max_id": "25",
    "has_more": true,
    "should_limit_list_of_followers": false,
    "use_clickable_see_more": false,
    "follow_ranking_token": "5de8222f07044483a35fc76341d21637|38589907806|osr",
    "status": "ok"
  },
  "next_page_id": "25"
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/clips` { #get-v2userclips .endpoint data-toc-label="/v2/user/clips" }

Reels of a user, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | No | Id of user account |
| `page_id` | string | No | Use value of field `next_page_id` from response for getting next page. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/clips?user_id=787132"
    # Next page: add page_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_clips_v2(user_id="787132")
    # Next page: cl.user_clips_v2(user_id="787132", page_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/clips",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/clips?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_clips_v2_user_clips_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "items": [
      {
        "media": {
          "strong_id__": "3870025531093850440_1029649300",
          "id": "3870025531093850440_1029649300",
          "disable_caption_and_comment": false,
          "fbid": 18064241420343903,
          "deleted_reason": 0,
          "client_cache_key": "Mzg3MDAyNTUzMTA5Mzg1MDQ0MA==.3",
          "integrity_review_decision": "pending",
          "pk": "3870025531093850440",
          "is_affiliate_commission_eligible": false,
          "has_delayed_metadata": false,
          "mezql_token": "",
          "should_request_ads": false,
          "has_privately_liked": false,
          "is_quiet_post": false,
          "collaborator_edit_eligibility": false,
          "share_count_disabled": false,
          "is_reshare_of_text_post_app_media_in_ig": false,
          "is_visual_reply_commenter_notice_enabled": true,
          "translated_langs_for_autodub": [],
          "subtype_name_for_REST__": "XDTClipsMedia",
          "is_third_party_downloads_eligible": false,
          "image_versions2": {
            "additional_candidates": {
              "first_frame": {
                "estimated_scans_sizes": [
                  4454,
                  8908,
                  13363
                ],
                "height": 1136,
                "scans_profile": "e15",
                "url": "https://scontent-sof1-2.cdninstagram.com/...",
                "width": 640,
                "is_spatial_image": false
              },
              "igtv_first_frame": {
                "estimated_scans_sizes": [
                  4454,
                  8908,
                  13363
                ],
                "height": 1136,
                "scans_profile": "e15",
                "url": "https://scontent-sof1-2.cdninstagram.com/...",
                "width": 640,
                "is_spatial_image": false
              },
              "smart_frame": null
            },
            "candidates": [
              {
                "estimated_scans_sizes": [
                  18248,
                  36496,
                  54745
                ],
                "height": 1333,
                "scans_profile": "e35",
                "url": "https://scontent-sof1-2.cdninstagram.com/...",
                "width": 750,
                "is_spatial_image": false
              }
            ],
            "scrubber_spritesheet_info_candidates": {
              "default": {
                "file_size_kb": 271,
                "max_thumbnails_per_sprite": 105,
                "rendered_width": 96,
                "sprite_height": 1232,
                "sprite_urls": [
                  "https://scontent-sof1-2.cdninstagram.com/v/t51.71878-15/661377490_4446710915609804_6368747692439450584_n.jpg?_nc_ht=scon…"
                ],
                "sprite_width": 1500,
                "thumbnail_duration": 0.578352380952381,
                "thumbnail_height": 176,
                "thumbnail_width": 100,
                "thumbnails_per_row": 15,
                "total_thumbnail_num_per_sprite": 105,
                "video_length": 60.727
              }
            }
          },
          "media_type": 2,
          "original_width": 720,
          "original_height": 1280,
          "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiOGY0M2QyZWY2ZjdjNDM1ZDgzM2QwNjdmMGNlM2Nm…",
          "music_metadata": null,
          "has_tagged_users": true,
          "clips_tab_pinned_user_ids": [],
          "original_lang_for_translations": "en",
          "is_open_to_public_submission": false,
          "is_social_ufi_disabled": false,
          "timeline_pinned_user_ids": [],
          "taken_at": 1775566804,
          "photo_of_you": false,
          "can_see_insights_as_brand": false,
          "fundraiser_tag": {
            "has_standalone_fundraiser": false
          },
          "fb_user_tags": {
            "in": []
          },
          "media_overlay_info": null,
          "is_in_profile_grid": false,
          "profile_grid_control_enabled": false,
          "is_artist_pick": false,
          "media_notes": {
            "items": []
          },
          "product_type": "clips",
          "social_context": [],
          "subscribe_cta_visible": false,
          "creative_config": null,
          "is_cutout_sticker_allowed": false,
          "cutout_sticker_info": [],
          "is_tagged_media_shared_to_viewer_profile_grid": false,
          "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
          "meta_ai_suggested_prompts": [],
          "gen_ai_chat_with_ai_cta_info": null,
          "can_reply": false,
          "floating_context_items": [],
          "is_eligible_content_for_post_roll_ad": false,
          "related_ads_pivots_media_info": "USER_NOT_IN_TEST_GROUP",
          "eligible_insights_entrypoints": "NONE",
          "media_attributions_data": [],
          "media_ui_attributions_data": [],
          "media_ui_attributions_data_v2": [],
          "creator_product_link_infos": [],
          "is_eligible_for_poe": false,
          "is_eligible_for_organic_eager_refresh": false,
          "commerce_integrity_review_decision": "",
          "is_reuse_allowed": false,
          "logging_info_token": "GCAyZWJhNGI0ZGMzOTE0ZmExYmU4ODZkZTU3N2Y0ZWNmYngDcnZhAA==",
          "boost_unavailable_identifier": null,
          "boost_unavailable_reason": null,
          "boost_unavailable_reason_v2": null,
          "coauthor_producers": [
            {
              "strong_id__": "787132",
              "pk": 787132,
              "pk_id": "787132",
              "id": "787132",
              "username": "natgeo",
              "full_name": "National Geographic",
              "is_private": false,
              "is_verified": true,
              "profile_pic_id": "3865702555259028436_787132",
              "profile_pic_url": "https://scontent-sof1-2.cdninstagram.com/..."
            }
          ],
          "coauthor_producer_can_see_organic_insights": false,
          "invited_coauthor_producers": [],
          "collab_follow_button_info": {
            "show_follow_button": true,
            "is_owner_in_author_exp": true
          },
          "igbio_product": null,
          "is_paid_partnership": false,
          "reshare_count": 11778,
          "ig_media_sharing_disabled": false,
          "media_repost_count": 1214,
          "view_state_item_type": 128,
          "like_count": 51261,
          "top_likers": [],
          "hidden_likes_string_variant": -1,
          "caption": {
            "strong_id__": "18064245098343903",
            "bit_flags": 0,
            "created_at": 1775566807,
            "created_at_utc": 1775566807,
            "did_report_as_spam": false,
            "is_ranked_comment": false,
            "pk": "18064245098343903",
            "share_enabled": false,
            "content_type": "comment",
            "media_id": 3870025531093850440,
            "status": "Active",
            "type": 1,
            "user_id": 1029649300,
            "text": "Intruder alert! 🚨 Murder Hornets eat bees and their larvae, but these Asian honey bees aren't going to let their hive be…",
            "user": {
              "strong_id__": "1029649300",
              "pk": 1029649300,
              "pk_id": "1029649300",
              "id": "1029649300",
              "is_unpublished": false,
              "fbid_v2": 17841400519016088,
              "username": "natgeoanimals",
              "full_name": "National Geographic Animals",
              "is_private": false,
              "is_verified": true,
              "profile_pic_id": "3865698702530758137_1029649300",
              "profile_pic_url": "https://scontent-sof1-2.cdninstagram.com/..."
            },
            "is_covered": false,
            "private_reply_status": 0
          },
          "comment_count": 499,
          "comment_inform_treatment": {
            "action_type": null,
            "should_have_inform_treatment": false,
            "text": "",
            "url": null
          },
          "is_photo_comments_composer_enabled_for_author": false,
          "hide_view_all_comment_entrypoint": true,
          "locations": [],
          "play_count": 2626058,
          "ig_play_count": 2626058,
          "shop_routing_user_id": null,
          "featured_products": [],
          "are_remixes_crosspostable": true,
          "crosspost_metadata": {
            "fb_downstream_use_xpost_metadata": {
              "downstream_use_xpost_deny_reason": "NONE"
            }
          },
          "is_eligible_for_autodub": false,
          "is_eligible_for_autodub_upsell": false,
          "video_sticker_locales": [],
          "has_audio": true,
          "video_duration": 60.736000061035156,
          "is_dash_eligible": 1,
          "video_versions": [
            {
              "bandwidth": 1579353,
              "height": 1280,
              "id": "4284559321859069v",
              "type": 101,
              "url": "https://scontent-sof1-2.cdninstagram.com/...",
              "url_expiration_timestamp_us": null,
              "width": 720,
              "fallback": null
            }
          ],
          "number_of_qualities": 7,
          "video_codec": "vp09.00.30.08.00.01.01.01.00",
          "sharing_friction_info": {
            "should_have_sharing_friction": false,
            "bloks_app_url": null,
            "sharing_friction_payload": null
          },
          "gen_ai_detection_method": {
            "detection_method": "NONE"
          },
          "clips_demotion_control": {
            "title": "Not interested",
            "enable_word_wrapping": true,
            "confirmation_icon": "none",
            "title_style": "normal",
            "confirmation_title": "Post hidden",
            "confirmation_body": "We'll suggest fewer posts like this.",
            "confirmation_title_style": "large_left",
            "undo_style": "top_right",
            "confirmation_style": "bottomsheet",
            "followup_options": [
              {
                "text": "Don't suggest posts from natgeoanimals",
                "style": null,
                "id": "dislike_author",
                "data": "author_id:1029649300",
                "show_icon": true,
                "demotion_control": {
                  "confirmation_style": "bottomsheet",
                  "confirmation_icon": "eye-off-pano",
                  "confirmation_body": "We won't suggest posts from natgeoanimals.",
                  "undo_style": "inline"
                },
                "subtitle": null
              }
            ]
          },
          "user": {
            "pk": "1029649300",
            "id": "1029649300",
            "username": "natgeoanimals",
            "full_name": "National Geographic Animals",
            "profile_pic_url": "https://scontent-sof1-2.cdninstagram.com/...",
            "profile_pic_url_hd": null,
            "is_private": false,
            "is_verified": true
          },
          "community_notes_info": {
            "has_viewer_submitted_note": false,
            "note_submission_disabled": false,
            "enable_submission_friction": false,
            "is_eligible_for_request_a_note": true
          },
          "has_high_risk_gen_ai_inform_treatment": false,
          "caption_is_edited": false,
          "code": "DW1F7dciplI",
          "device_timestamp": 177556301582,
          "enable_media_notes_production": true,
          "filter_type": 0,
          "has_views_fetching": true,
          "is_post_live_clips_media": false,
          "like_and_view_counts_disabled": false,
          "original_media_has_visual_reply_media": false,
          "report_info": {
            "has_viewer_submitted_report": false
          },
          "is_organic_product_tagging_eligible": true,
          "can_viewer_reshare": true,
          "has_shared_to_fb": 0,
          "media_reposter_bottomsheet_enabled": false,
          "has_liked": false,
          "can_viewer_save": true,
          "is_comments_gif_composer_enabled": false,
          "video_url": "https://scontent-sof1-2.cdninstagram.com/...",
          "image_versions": [
            {
              "estimated_scans_sizes": [
                18248,
                36496,
                54745
              ],
              "height": 1333,
              "scans_profile": "e35",
              "url": "https://scontent-sof1-2.cdninstagram.com/...",
              "width": 750,
              "is_spatial_image": false
            }
          ],
          "thumbnail_url": "https://scontent-sof1-2.cdninstagram.com/...",
          "location": null,
          "usertags": [],
          "taken_at_ts": 1775566804,
          "sponsor_tags": []
        }
      }
    ],
    "paging_info": {
      "max_id": "QVFDbDVDUGFoY2tWNW10Uk05N1NoTDE3Zk5GU2RvM1hINWRtdTB6TEFXZDlRbC1IeDZjYmRSdWlYT2x4VlU3X0FaWE5yRUtEdHBNYUJ5QkE1OVNsXzdqNw==",
      "more_available": true
    },
    "status": "ok"
  },
  "next_page_id": "QVFDbDVDUGFoY2tWNW10Uk05N1NoTDE3Zk5GU2RvM1hINWRtdTB6TEFXZDlRbC1IeDZjYmRSdWlYT2x4VlU3X0FaWE5yRUtEdHBNYUJ5QkE1OVNsXzdqNw=="
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/stories/by/username` { #get-v2userstoriesbyusername .endpoint data-toc-label="/v2/user/stories/by/username" }

Active stories of a user by username.

If speed is crucial, it's more efficient to use the by/id endpoint for quicker responses.

**Cost:** 3 requests per call, 2 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |
| `force` | boolean | No | Skip account privacy check |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/stories/by/username?username=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_stories_by_username_v2(username="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/stories/by/username",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"username": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/stories/by/username?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_stories_by_username_v2_user_stories_by_username_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "broadcast": null,
  "reel": {
    "id": 787132,
    "strong_id__": "787132",
    "latest_reel_media": 1775659002,
    "seen": 0,
    "can_reply": false,
    "can_gif_quick_reply": true,
    "can_reshare": true,
    "reel_type": "user_reel",
    "ad_expiry_timestamp_in_millis": null,
    "is_cta_sticker_available": null,
    "should_treat_link_sticker_as_cta": null,
    "pool_refresh_ttl_in_sec": null,
    "can_react_with_avatar": false,
    "prefetch_count": 0,
    "expiring_at": 1775745402,
    "user": {
      "strong_id__": "787132",
      "pk": 787132,
      "pk_id": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "is_private": false,
      "is_ring_creator": false,
      "show_ring_award": false,
      "is_verified": true,
      "profile_pic_id": "3865702555259028436_787132",
      "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
      "interop_messaging_user_fbid": 113671860027320,
      "is_creator_agent_enabled": false,
      "transparency_product_enabled": false,
      "is_screenshot_blocking_enabled": false
    },
    "items": [
      {
        "strong_id__": "3870828041672894129_787132",
        "id": "3870828041672894129_787132",
        "expiring_at": 1775745075,
        "pk": 3870828041672894129,
        "is_visual_reply_commenter_notice_enabled": true,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_reel_media": true,
        "fbid": 18311197711278628,
        "mezql_token": "",
        "should_request_ads": false,
        "is_terminal_video_segment": false,
        "integrity_review_decision": "pending",
        "client_cache_key": "Mzg3MDgyODA0MTY3Mjg5NDEyOQ==.3",
        "has_privately_liked": false,
        "user": {
          "strong_id__": "787132",
          "id": "787132",
          "pk": 787132,
          "fbid_v2": 17841400573960012,
          "pk_id": "787132",
          "eligible_for_text_app_activation_badge": false,
          "account_type": 2,
          "is_private": false,
          "account_badges": [],
          "full_name": "National Geographic",
          "is_verified": true,
          "profile_pic_id": "3865702555259028436_787132",
          "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
          "username": "natgeo",
          "user_activation_info": {}
        },
        "shop_routing_user_id": null,
        "subscribe_cta_visible": false,
        "commenting_disabled_for_viewer": true,
        "hide_view_all_comment_entrypoint": false,
        "caption": null,
        "is_dash_eligible": 1,
        "video_codec": "vp09.00.21.08.00.01.01.01.00",
        "number_of_qualities": 3,
        "video_versions": [
          {
            "bandwidth": 1746448,
            "height": 1280,
            "id": "26262506683371587v",
            "type": 101,
            "url": "https://scontent-lga3-1.cdninstagram.com/...",
            "url_expiration_timestamp_us": null,
            "width": 720,
            "fallback": null
          }
        ],
        "video_duration": 15.0,
        "has_audio": true,
        "can_see_insights_as_brand": false,
        "media_type": 2,
        "original_media_type": 2,
        "fundraiser_tag": {
          "has_standalone_fundraiser": false
        },
        "sharing_friction_info": {
          "bloks_app_url": null,
          "should_have_sharing_friction": false,
          "sharing_friction_payload": null
        },
        "has_translation": false,
        "sponsor_tags": [
          {
            "permission": false,
            "sponsor_id": null,
            "username": null,
            "is_pending": false,
            "sponsor": {
              "strong_id__": "304662892",
              "pk": 304662892,
              "pk_id": "304662892",
              "id": "304662892",
              "username": "prada",
              "full_name": "Prada",
              "is_private": false,
              "is_verified": true,
              "profile_pic_id": "3256058276699330356_304662892",
              "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
              "is_unpublished": false,
              "follower_count": 34037491
            }
          }
        ],
        "coauthor_producers": [],
        "media_overlay_info": null,
        "profile_grid_control_enabled": false,
        "image_versions2": {
          "candidates": [
            {
              "estimated_scans_sizes": [
                3902,
                7804,
                11707
              ],
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-lga3-3.cdninstagram.com/...",
              "width": 640,
              "is_spatial_image": false
            }
          ]
        },
        "original_width": 720,
        "original_height": 1280,
        "is_paid_partnership": true,
        "music_metadata": null,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiZDJmYjJlMmU0MWNjNDA3NmExNGQ2NjFiZmUzMDZh…",
        "ig_media_sharing_disabled": false,
        "crosspost_metadata": {
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boost_unavailable_reason_v2": null,
        "creative_config": null,
        "cutout_sticker_info": [],
        "can_hype": false,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "has_high_risk_gen_ai_inform_treatment": false,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
        "is_open_to_public_submission": false,
        "media_attributions_data": [],
        "taken_at": 1775658675,
        "product_type": "story",
        "has_liked": false,
        "can_viewer_save": false,
        "is_organic_product_tagging_eligible": true,
        "device_timestamp": 1775658676503732,
        "code": "DW38ZhqiKax",
        "caption_is_edited": false,
        "original_media_has_visual_reply_media": false,
        "is_quicksnap_recap": false,
        "deleted_reason": 0,
        "is_story_image_with_music": false,
        "filter_type": 0,
        "archive_story_deletion_ts": 0,
        "can_send_prompt": false,
        "is_arirang_prize": false,
        "is_first_take": false,
        "is_from_ayt_clips_inspiration": false,
        "is_from_discovery_surface": false,
        "is_rollcall_v2": false,
        "supports_reel_reactions": true,
        "is_photo_mash_story": false,
        "can_reshare": true,
        "can_reply": false,
        "can_mention_back": false,
        "can_play_spotify_audio": false,
        "is_superlative": false,
        "show_one_tap_fb_share_tooltip": true,
        "can_mention_share": false,
        "is_viewer_mentioned": false,
        "wearables_creator_tools_info": [],
        "wearable_shared_media_resolutions": [],
        "reel_mentions": [
          {
            "end_time_ms": 86400.0,
            "height": 0.0,
            "id": "1517189826474103",
            "is_fb_sticker": 0,
            "is_hidden": 0,
            "is_pinned": 0,
            "is_sticker": 1,
            "rotation": 0.0,
            "start_time_ms": 0.0,
            "width": 0.0,
            "x": 0.0,
            "y": 0.0,
            "z": 0,
            "user": {
              "strong_id__": "304662892",
              "id": "304662892",
              "pk": 304662892,
              "pk_id": "304662892",
              "username": "prada",
              "full_name": "Prada",
              "is_private": false,
              "is_verified": true,
              "profile_pic_id": "3256058276699330356_304662892",
              "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/..."
            }
          }
        ]
      }
    ],
    "is_nux": false,
    "has_besties_media": false,
    "media_count": 7,
    "media_ids": [
      3870828041672894129,
      3870828324352170239,
      3870828687528621445
    ],
    "has_fan_club_media": false,
    "show_fan_club_stories_teaser": false,
    "is_cacheable": true,
    "disabled_reply_types": [
      "story_remix_reply",
      "story_selfie_reply",
      "story_voice_reply"
    ],
    "is_archived": false,
    "show_expiration_tray_signal": false
  },
  "unviewable_authors_info": null,
  "status": "ok"
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/tag/medias` { #get-v2usertagmedias .endpoint data-toc-label="/v2/user/tag/medias" }

Posts a user is tagged in, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | No | Id of user account |
| `page_id` | string | No | Use value of field `next_page_id` from response for getting next page. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/tag/medias?user_id=787132"
    # Next page: add page_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_tag_medias_v2(user_id="787132")
    # Next page: cl.user_tag_medias_v2(user_id="787132", page_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/tag/medias",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/tag/medias?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/usertag_medias_v2_user_tag_medias_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "num_results": 21,
    "more_available": true,
    "items": [
      {
        "strong_id__": "1929261108986102451_429173",
        "id": "1929261108986102451_429173",
        "fbid": 18006729904037433,
        "deleted_reason": 0,
        "client_cache_key": "MTkyOTI2MTEwODk4NjEwMjQ1MQ==.3",
        "integrity_review_decision": "approved",
        "pk": "1929261108986102451",
        "has_delayed_metadata": false,
        "mezql_token": "",
        "should_request_ads": false,
        "has_privately_liked": false,
        "is_quiet_post": false,
        "collaborator_edit_eligibility": false,
        "share_count_disabled": false,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_visual_reply_commenter_notice_enabled": true,
        "subtype_name_for_REST__": "XDTFeedMedia",
        "has_views_fetching_on_search_grid": false,
        "image_versions2": {
          "candidates": [
            {
              "estimated_scans_sizes": [
                50179,
                100358,
                150537
              ],
              "height": 1334,
              "scans_profile": "e35",
              "url": "https://scontent-sjc3-1.cdninstagram.com/...",
              "width": 1080,
              "is_spatial_image": false
            }
          ]
        },
        "media_type": 1,
        "original_width": 1080,
        "original_height": 1334,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiNTAzMjZhNTg1MjFkNDdhMDk0Mjk1MDhkNDM0Yzg5…",
        "music_metadata": {
          "audio_type": null,
          "music_canonical_id": "0",
          "pinned_media_ids": null,
          "music_info": null,
          "original_sound_info": null
        },
        "clips_tab_pinned_user_ids": [],
        "is_open_to_public_submission": false,
        "is_social_ufi_disabled": false,
        "timeline_pinned_user_ids": [],
        "taken_at": 1544205867,
        "usertags": [
          {
            "user": {
              "pk": "1709655155",
              "id": "1709655155",
              "username": "fromwhereidrone",
              "full_name": "From Where I Drone®",
              "profile_pic_url": "https://scontent-sjc3-1.cdninstagram.com/...",
              "profile_pic_url_hd": null,
              "is_private": false,
              "is_verified": false
            },
            "x": 0.9639999866000001,
            "y": 0.0160000008
          }
        ],
        "photo_of_you": false,
        "can_see_insights_as_brand": false,
        "fundraiser_tag": {
          "has_standalone_fundraiser": false
        },
        "fb_user_tags": {
          "in": []
        },
        "mashup_info": {
          "can_toggle_mashups_allowed": false,
          "formatted_mashups_count": null,
          "has_been_mashed_up": false,
          "has_nonmimicable_additional_audio": false,
          "is_creator_requesting_mashup": false,
          "is_light_weight_check": true,
          "is_light_weight_reuse_allowed_check": true,
          "is_pivot_page_available": false,
          "is_reuse_allowed": false,
          "mashup_type": null,
          "mashups_allowed": false,
          "mashups_allowed_for_carousel": false,
          "non_privacy_filtered_mashups_media_count": 0,
          "privacy_filtered_mashups_media_count": null,
          "original_media": null
        },
        "media_overlay_info": null,
        "is_in_profile_grid": false,
        "profile_grid_control_enabled": false,
        "media_notes": {
          "items": []
        },
        "product_type": "feed",
        "subscribe_cta_visible": false,
        "creative_config": null,
        "is_cutout_sticker_allowed": false,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
        "meta_ai_suggested_prompts": [],
        "gen_ai_chat_with_ai_cta_info": null,
        "can_reply": false,
        "floating_context_items": [],
        "is_eligible_content_for_post_roll_ad": false,
        "related_ads_pivots_media_info": "USER_NOT_IN_TEST_GROUP",
        "eligible_insights_entrypoints": "NONE",
        "media_attributions_data": [],
        "is_eligible_for_poe": false,
        "is_eligible_for_organic_eager_refresh": false,
        "is_reuse_allowed": false,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boost_unavailable_reason_v2": null,
        "coauthor_producers": [],
        "coauthor_producer_can_see_organic_insights": false,
        "invited_coauthor_producers": [],
        "product_suggestions": [],
        "igbio_product": null,
        "is_paid_partnership": false,
        "reshare_count": 11,
        "ig_media_sharing_disabled": false,
        "media_repost_count": 2,
        "like_count": 14016,
        "top_likers": [],
        "hidden_likes_string_variant": -1,
        "caption": {
          "strong_id__": "18006729967037433",
          "bit_flags": 0,
          "created_at": 1544205875,
          "created_at_utc": 1544205875,
          "did_report_as_spam": false,
          "is_ranked_comment": false,
          "pk": "18006729967037433",
          "share_enabled": false,
          "content_type": "comment",
          "media_id": 1929261108986102451,
          "status": "Active",
          "type": 1,
          "user_id": 429173,
          "text": "Vardzia is a cave monastery site located in southern Georgia. It is excavated from the slopes of the Erusheti Mountain o…",
          "user": {
            "strong_id__": "429173",
            "pk": 429173,
            "pk_id": "429173",
            "id": "429173",
            "is_unpublished": false,
            "fbid_v2": 17841401355190006,
            "username": "hynecheck",
            "full_name": "Hynek Hampl",
            "is_private": false,
            "is_verified": false,
            "profile_pic_id": "3301920468198178307_429173",
            "profile_pic_url": "https://scontent-sjc6-1.cdninstagram.com/..."
          },
          "is_covered": false,
          "private_reply_status": 0
        },
        "comment_count": 579,
        "can_view_more_preview_comments": false,
        "preview_comments": [],
        "comment_likes_enabled": true,
        "comment_inform_treatment": {
          "action_type": null,
          "should_have_inform_treatment": false,
          "text": "",
          "url": null
        },
        "is_photo_comments_composer_enabled_for_author": false,
        "hide_view_all_comment_entrypoint": true,
        "location": {
          "pk": 250376789,
          "name": "Vardzia, Aspindzis Raioni, Georgia",
          "phone": "",
          "website": "",
          "category": "",
          "hours": {},
          "address": "",
          "city": "",
          "zip": null,
          "lng": 43.2575,
          "lat": 41.3753,
          "external_id": "109068119127535",
          "external_id_source": "facebook_places"
        },
        "locations": [],
        "shop_routing_user_id": null,
        "featured_products": [],
        "crosspost_metadata": {
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "sharing_friction_info": {
          "should_have_sharing_friction": false,
          "bloks_app_url": null,
          "sharing_friction_payload": null
        },
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "user": {
          "pk": "429173",
          "id": "429173",
          "username": "hynecheck",
          "full_name": "Hynek Hampl",
          "profile_pic_url": "https://scontent-sjc6-1.cdninstagram.com/...",
          "profile_pic_url_hd": null,
          "is_private": false,
          "is_verified": false
        },
        "community_notes_info": {
          "has_viewer_submitted_note": false,
          "note_submission_disabled": false,
          "enable_submission_friction": false,
          "is_eligible_for_request_a_note": true
        },
        "has_high_risk_gen_ai_inform_treatment": false,
        "caption_is_edited": true,
        "code": "BrGHMHIF8Kz",
        "device_timestamp": 1544205867,
        "enable_media_notes_production": true,
        "filter_type": 0,
        "has_views_fetching": true,
        "like_and_view_counts_disabled": false,
        "original_media_has_visual_reply_media": false,
        "report_info": {
          "has_viewer_submitted_report": false
        },
        "is_organic_product_tagging_eligible": true,
        "can_viewer_reshare": true,
        "has_shared_to_fb": 0,
        "media_reposter_bottomsheet_enabled": false,
        "has_liked": false,
        "can_viewer_save": true,
        "is_comments_gif_composer_enabled": true,
        "image_versions": [
          {
            "estimated_scans_sizes": [
              50179,
              100358,
              150537
            ],
            "height": 1334,
            "scans_profile": "e35",
            "url": "https://scontent-sjc3-1.cdninstagram.com/...",
            "width": 1080,
            "is_spatial_image": false
          }
        ],
        "thumbnail_url": "https://scontent-sjc3-1.cdninstagram.com/...",
        "taken_at_ts": 1544205867,
        "sponsor_tags": [],
        "play_count": 0
      }
    ],
    "auto_load_more_enabled": true,
    "next_max_id": 1926933891264902156,
    "new_photos": [],
    "requires_review": false,
    "total_count": 1123,
    "status": "ok"
  },
  "next_page_id": "1926933891264902156"
}
```

</details>

## <span class="http-method">GET</span> `/a2/user` { #get-a2user .endpoint data-toc-label="/a2/user" }

Profile by username from Instagram's legacy web API.

**Cost:** 2 requests per call. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/a2/user?username=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_a2(username="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/a2/user",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"username": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/a2/user?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_a2_user_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "graphql": {
    "user": {
      "id": "787132",
      "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
      "full_name": "National Geographic",
      "edge_followed_by": {
        "count": 274988953
      },
      "edge_follow": {
        "count": 193
      },
      "profile_pic_url": "https://scontent-xxc1-1.cdninstagram.com/...",
      "profile_pic_url_hd": "https://scontent-xxc1-1.cdninstagram.com/...",
      "edge_owner_to_timeline_media": {
        "count": 31529,
        "edges": [
          {
            "node": {
              "id": "3865659729796199935",
              "shortcode": "DWllQsJCPX_",
              "display_url": "https://scontent-ord5-1.cdninstagram.com/...",
              "thumbnail_url": "https://scontent-ord5-1.cdninstagram.com/...",
              "video_url": "https://scontent-ord5-2.cdninstagram.com/...",
              "__typename": "GraphVideo",
              "product_type": "clips",
              "title": "",
              "video_duration": 60.10100173950195,
              "video_view_count": 0,
              "edge_media_to_caption": {
                "edges": [
                  {
                    "node": {
                      "text": "This Earth Month, step into wonder with National Geographic as we celebrate everything that makes our planet so extraord…"
                    }
                  }
                ]
              },
              "edge_media_to_comment": {
                "count": 236
              },
              "edge_liked_by": {
                "count": 35897
              },
              "edge_media_preview_like": {
                "count": 35897
              }
            }
          },
          {
            "node": {
              "id": "3844732796656436386",
              "shortcode": "DVbPBu5AESi",
              "display_url": "https://scontent-ord5-3.cdninstagram.com/...",
              "thumbnail_url": "https://scontent-ord5-3.cdninstagram.com/...",
              "video_url": "https://scontent-ord5-2.cdninstagram.com/...",
              "__typename": "GraphVideo",
              "product_type": "clips",
              "title": "",
              "video_duration": 60.07400131225586,
              "video_view_count": 0,
              "edge_media_to_caption": {
                "edges": [
                  {
                    "node": {
                      "text": "Small in size, but their impact on our planet is huge 🐝 Join @bertiegregory as he explores the weird and wonderful world…"
                    }
                  }
                ]
              },
              "edge_media_to_comment": {
                "count": 614
              },
              "edge_liked_by": {
                "count": 66087
              },
              "edge_media_preview_like": {
                "count": 66087
              }
            }
          }
        ]
      }
    }
  }
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/highlights` { #get-v2userhighlights .endpoint data-toc-label="/v2/user/highlights" }

Story highlights of a user by user ID.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `amount` | integer | No | Deprecated and ignored. Use page_id / next_page_id to paginate. Default: `20` |
| `page_id` | string | No | Use value of field `next_page_id` from response for getting next page. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/highlights?user_id=1114341851"
    # Next page: add page_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_highlights_v2(user_id="1114341851")
    # Next page: cl.user_highlights_v2(user_id="1114341851", page_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/highlights",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "1114341851"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/highlights?user_id=1114341851",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_highlights_v2_user_highlights_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "tray": [
      {
        "strong_id__": "highlight:18415168747119768",
        "id": "highlight:18415168747119768",
        "reel_type": "highlight_reel",
        "title": "Australia 25",
        "created_at": 1760617676,
        "is_pinned_highlight": false,
        "prefetch_count": 0,
        "highlight_reel_type": "DEFAULT",
        "is_converted_to_clips": false,
        "is_nux": false,
        "can_gif_quick_reply": true,
        "can_reshare": true,
        "is_archived": false,
        "cover_media": {
          "crop_rect": [
            0,
            0.21843291995490413,
            1
          ],
          "media_id": "3738052766552968887_1114341851",
          "upload_id": null,
          "cropped_image_version": {
            "height": 150,
            "scans_profile": "",
            "url": "https://scontent-vie1-1.cdninstagram.com/...",
            "width": 150
          },
          "full_image_version": null
        },
        "ranked_position": -1760617676,
        "seen_ranked_position": -1760617676,
        "media_count": 100,
        "updated_timestamp": 1760617676,
        "latest_reel_media": 1760084710,
        "seen": null,
        "can_reply": true,
        "can_react_with_avatar": false,
        "contains_stitched_media_blocked_by_rm": false,
        "user": {
          "strong_id__": "1114341851",
          "pk": "1114341851",
          "pk_id": "1114341851",
          "id": "1114341851",
          "username": "nilova.mila",
          "full_name": "Mila Nilova | Путешествия, Семья, Дом, Творчество, Хоумскулинг",
          "is_private": false,
          "is_verified": false,
          "profile_pic_id": "3798513769124094296_1114341851",
          "profile_pic_url": "https://scontent-vie1-1.cdninstagram.com/...",
          "account_badges": [],
          "interop_messaging_user_fbid": 115919179800872,
          "is_creator_agent_enabled": false
        },
        "pk": "18415168747119768",
        "items": []
      }
    ],
    "last_paginated_highlights_node_edited_at_ts": null,
    "has_fetched_all_remaining_highlights": null,
    "suggested_highlights": {},
    "cursor": "QVFEUUNmaU95a2g4a1A1R0pjRlpzZGhHdjMyYnYwbjVaNlFDWWxxWUdTQVZaak9fWDg2NVNrQzdCeVpvQlV4S1pSbWYzQ3J4aThUY1hYUXB0R1FCRFVDSg==",
    "highlights_tray_type": "DEFAULT",
    "status": "ok"
  },
  "next_page_id": null
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/highlights/by/username` { #get-v2userhighlightsbyusername .endpoint data-toc-label="/v2/user/highlights/by/username" }

Story highlights of a user by username.

If speed is crucial, it's more efficient to use the by/id endpoint for quicker responses.

**Cost:** 3 requests per call, 2 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |
| `amount` | integer | No | Deprecated and ignored. Use page_id / next_page_id to paginate. Default: `20` |
| `page_id` | string | No | Use value of field `next_page_id` from response for getting next page. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/highlights/by/username?username=nike"
    # Next page: add page_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_highlights_by_username_v2(username="nike")
    # Next page: cl.user_highlights_by_username_v2(username="nike", page_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/highlights/by/username",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"username": "nike"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/highlights/by/username?username=nike",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_highlights_by_username_v2_user_highlights_by_username_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "response": {
    "tray": [
      {
        "strong_id__": "highlight:17975319242920589",
        "id": "highlight:17975319242920589",
        "reel_type": "highlight_reel",
        "title": "Just Do It",
        "created_at": 1757529224,
        "is_pinned_highlight": false,
        "prefetch_count": 0,
        "highlight_reel_type": "DEFAULT",
        "is_converted_to_clips": false,
        "is_nux": false,
        "can_gif_quick_reply": true,
        "can_reshare": true,
        "is_archived": false,
        "cover_media": {
          "crop_rect": null,
          "media_id": null,
          "upload_id": null,
          "cropped_image_version": {
            "height": 150,
            "scans_profile": "",
            "url": "https://scontent-lax7-1.cdninstagram.com/...",
            "width": 150
          },
          "full_image_version": null
        },
        "ranked_position": -1758300565,
        "seen_ranked_position": -1758300565,
        "media_count": 49,
        "updated_timestamp": 1758300565,
        "latest_reel_media": 1758300505,
        "seen": null,
        "can_reply": true,
        "can_react_with_avatar": false,
        "contains_stitched_media_blocked_by_rm": false,
        "user": {
          "strong_id__": "13460080",
          "pk": "13460080",
          "pk_id": "13460080",
          "id": "13460080",
          "username": "nike",
          "full_name": "Nike",
          "is_private": false,
          "is_verified": true,
          "profile_pic_id": "3727349705534754477_13460080",
          "profile_pic_url": "https://scontent-lax3-2.cdninstagram.com/...",
          "account_badges": [],
          "interop_messaging_user_fbid": 113294420064920,
          "is_creator_agent_enabled": false
        },
        "pk": "17975319242920589",
        "items": []
      }
    ],
    "last_paginated_highlights_node_edited_at_ts": null,
    "has_fetched_all_remaining_highlights": null,
    "suggested_highlights": {},
    "cursor": null,
    "highlights_tray_type": "DEFAULT",
    "status": "ok"
  },
  "next_page_id": null
}
```

</details>

## <span class="http-method">GET</span> `/v2/userstream/by/username` { #get-v2userstreambyusername .endpoint data-toc-label="/v2/userstream/by/username" }

Profile by username, in the streamed format of the Instagram app.

If speed is crucial, it's more efficient to use the by/id endpoint for quicker responses.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/userstream/by/username?username=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.userstream_by_username_v2(username="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/userstream/by/username",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"username": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/userstream/by/username?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/userstream_by_username_v2_userstream_by_username_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "stream_rows": [
    {
      "user": {
        "strong_id__": "787132",
        "pk": 787132,
        "id": "787132",
        "full_name": "National Geographic",
        "username": "natgeo",
        "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
        "profile_pic_url": "https://scontent-prg1-1.cdninstagram.com/..."
      },
      "status": "ok"
    },
    {
      "user": {
        "strong_id__": "787132",
        "id": "787132",
        "pk": 787132,
        "is_opal_enabled": false,
        "eligible_for_text_app_activation_badge": false,
        "highlights_tray_type": "DEFAULT",
        "account_type": 2,
        "profile_pic_url": "https://scontent-prg1-1.cdninstagram.com/...",
        "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
        "bio_links": [
          {
            "link_id": 17954981494900183,
            "url": "http://visitstore.bio/natgeo",
            "lynx_url": "https://l.instagram.com/?u=http%3A%2F%2Fvisitstore.bio%2Fnatgeo%3Futm_source%3Dig%26utm_medium%3Dsocial%26utm_content%3D…",
            "link_type": "external",
            "title": "",
            "media_type": "none",
            "image_url": "",
            "icon_url": "",
            "media_accent_color_hex": "",
            "is_pinned": false,
            "is_verified": false,
            "open_external_url_with_in_app_browser": true,
            "click_id": "PAZXh0bgNhZW0CMTEAc3J0YwZhcHBfaWQPNTY3MDY3MzQzMzUyNDI3AAGn6ql2xXb9C45w3X6g5IQpElfbMRLG7-FUKNnP5AQOZiSr1T_LXrEdy0oil-Q_ae…",
            "creation_source": "NONE"
          }
        ],
        "is_call_to_action_enabled": false,
        "is_business": true,
        "biography_with_entities": {
          "raw_text": "Step into wonder and find your inner explorer with National Geographic 🌎",
          "entities": []
        },
        "is_profile_picture_expansion_enabled": true,
        "show_schools_badge": null,
        "text_post_app_badge_label": "natgeo",
        "text_post_new_post_count": 5,
        "text_post_app_joiner_number": 672534,
        "text_post_app_joiner_number_label": "672,534",
        "recon_features": {
          "enable_recon_cta": true
        },
        "media_count": 31529,
        "trial_clips_rate_limiting": {
          "warning_title": "You can share one more trial reel",
          "at_limit_title": "You've reached the limit",
          "warning_body": "You've almost reached the limit. Once you share this trial reel, you'll need to wait up to 24 hours to start using trial reels again.",
          "at_limit_body": "You've shared the maximum number of trial reels allowed within 24 hours. You can share this reel to everyone now as a re…",
          "count": 20
        },
        "is_prime_onboarding_account": false,
        "is_onboarding_account": false,
        "show_ring_award": false,
        "ring_creator_metadata": {},
        "is_verified": true,
        "is_ring_creator": false,
        "is_private": false,
        "username": "natgeo",
        "full_name": "National Geographic",
        "birthday_today_visibility_for_viewer": "NOT_VISIBLE",
        "following_count": 193,
        "follower_count": 274988954
      },
      "status": "ok"
    }
  ]
}
```

</details>

## <span class="http-method">GET</span> `/v2/userstream/by/id` { #get-v2userstreambyid .endpoint data-toc-label="/v2/userstream/by/id" }

Profile by user ID, in the streamed format of the Instagram app.

If speed is crucial, it's more efficient to use the by/id endpoint for quicker responses.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | User ID (`pk`), for example `787132` |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/userstream/by/id?id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.userstream_by_id_v2(id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/userstream/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "787132"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/userstream/by/id?id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/userstream_by_id_v2_userstream_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "stream_rows": [
    {
      "user": {
        "strong_id__": "787132",
        "pk": 787132,
        "id": "787132",
        "full_name": "National Geographic",
        "username": "natgeo",
        "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
        "profile_pic_url": "https://scontent-sof1-2.cdninstagram.com/..."
      },
      "status": "ok"
    },
    {
      "user": {
        "strong_id__": "787132",
        "id": "787132",
        "pk": 787132,
        "is_opal_enabled": false,
        "eligible_for_text_app_activation_badge": false,
        "highlights_tray_type": "DEFAULT",
        "account_type": 2,
        "profile_pic_url": "https://scontent-sof1-2.cdninstagram.com/...",
        "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
        "bio_links": [
          {
            "link_id": 17954981494900183,
            "url": "http://visitstore.bio/natgeo",
            "lynx_url": "https://l.instagram.com/?u=http%3A%2F%2Fvisitstore.bio%2Fnatgeo%3Futm_source%3Dig%26utm_medium%3Dsocial%26utm_content%3D…",
            "link_type": "external",
            "title": "",
            "media_type": "none",
            "image_url": "",
            "icon_url": "",
            "media_accent_color_hex": "",
            "is_pinned": false,
            "is_verified": false,
            "open_external_url_with_in_app_browser": true,
            "creation_source": "NONE"
          }
        ],
        "is_call_to_action_enabled": false,
        "is_business": true,
        "biography_with_entities": {
          "raw_text": "Step into wonder and find your inner explorer with National Geographic 🌎",
          "entities": []
        },
        "is_profile_picture_expansion_enabled": true,
        "show_schools_badge": null,
        "text_post_app_badge_label": "natgeo",
        "text_post_new_post_count": 5,
        "text_post_app_joiner_number": 672534,
        "text_post_app_joiner_number_label": "672,534",
        "recon_features": {
          "enable_recon_cta": true
        },
        "media_count": 31529,
        "trial_clips_rate_limiting": {
          "warning_title": "You can share one more trial reel",
          "at_limit_title": "You've reached the limit",
          "warning_body": "You've almost reached the limit. Once you share this trial reel, you'll need to wait up to 24 hours to start using trial reels again.",
          "at_limit_body": "You've shared the maximum number of trial reels allowed within 24 hours. You can share this reel to everyone now as a re…",
          "count": 20
        },
        "is_prime_onboarding_account": false,
        "is_onboarding_account": false,
        "show_ring_award": false,
        "ring_creator_metadata": {},
        "is_verified": true,
        "is_ring_creator": false,
        "is_private": false,
        "username": "natgeo",
        "full_name": "National Geographic",
        "birthday_today_visibility_for_viewer": "NOT_VISIBLE",
        "following_count": 193,
        "follower_count": 274988954
      },
      "status": "ok"
    }
  ]
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/suggested/profiles` { #get-v2usersuggestedprofiles .endpoint data-toc-label="/v2/user/suggested/profiles" }

Accounts Instagram suggests next to a profile.

expand_suggestion=True for more detailed response

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `expand_suggestion` | boolean | No | `true` for a more detailed response. Default: `false` |
| `safe_int` | boolean | No | Convert all big integers to strings |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/suggested/profiles?user_id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_suggested_profiles_v2(user_id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/suggested/profiles",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/suggested/profiles?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/fetch_suggestion_details_v2_user_suggested_profiles_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "users": [
    {
      "strong_id__": "373961533",
      "pk": 373961533,
      "pk_id": "373961533",
      "id": "373961533",
      "username": "rainforestalliance",
      "full_name": "Rainforest Alliance",
      "is_private": false,
      "is_verified": true,
      "profile_pic_id": "3778293340623238872_373961533",
      "profile_pic_url": "https://scontent-prg1-1.cdninstagram.com/...",
      "chaining_info": {
        "sources": "",
        "algorithm": null
      },
      "profile_chaining_secondary_label": "Rainforest Alliance",
      "social_context": "Rainforest Alliance"
    },
    {
      "strong_id__": "6860189",
      "pk": 6860189,
      "pk_id": "6860189",
      "id": "6860189",
      "username": "lilbieber",
      "full_name": "Justin Bieber",
      "is_private": false,
      "is_verified": true,
      "profile_pic_id": "3723351201745598446_6860189",
      "profile_pic_url": "https://scontent-prg1-1.cdninstagram.com/...",
      "chaining_info": {
        "sources": "",
        "algorithm": null
      },
      "profile_chaining_secondary_label": "Justin Bieber",
      "social_context": "Justin Bieber"
    },
    {
      "strong_id__": "305701719",
      "pk": 305701719,
      "pk_id": "305701719",
      "id": "305701719",
      "username": "jlo",
      "full_name": "Jennifer Lopez",
      "is_private": false,
      "is_verified": true,
      "profile_pic_id": "3832165777018273796_305701719",
      "profile_pic_url": "https://scontent-prg1-1.cdninstagram.com/...",
      "chaining_info": {
        "sources": "",
        "algorithm": null
      },
      "profile_chaining_secondary_label": "Jennifer Lopez",
      "social_context": "Jennifer Lopez"
    }
  ],
  "is_backup": false,
  "is_recommend_account": false,
  "chaining_upsell_cards": [],
  "follow_ranking_token": "1dcf20a616fb4cfc9d3b7cc930d94ab2|35147819905|chaining",
  "status": "ok"
}
```

</details>

## <span class="http-method">GET</span> `/v2/user/explore/businesses/by/id` { #get-v2userexplorebusinessesbyid .endpoint data-toc-label="/v2/user/explore/businesses/by/id" }

Recommended accounts in the business category of a user.

Get list of recommended accounts for business category of the user by his id

**Cost:** 2 requests per call. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/user/explore/businesses/by/id?user_id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_explore_businesses_by_id_v2(user_id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/user/explore/businesses/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/user/explore/businesses/by/id?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/explore_businesses_by_id_v2_user_explore_businesses_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "category_id": 0,
  "items": [
    {
      "user": {
        "strong_id__": "5445218106",
        "pk": 5445218106,
        "pk_id": "5445218106",
        "fbid_v2": 17841405343200652,
        "third_party_downloads_enabled": 1,
        "can_hide_category": true,
        "can_hide_public_contacts": true,
        "id": "5445218106",
        "profile_pic_id": "1511834005069211669_5445218106",
        "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
        "is_verified": false,
        "username": "the_scientist_magazine",
        "full_name": "The Scientist Magazine",
        "is_private": false,
        "has_anonymous_profile_picture": false,
        "latest_reel_media": 1775657053,
        "account_badges": [],
        "should_show_category": true,
        "category_id": "2233",
        "is_category_tappable": true,
        "should_show_public_contacts": true,
        "category": "Media/news company"
      },
      "media_previews": [
        {
          "media_id": 3865741383072792696,
          "media_fbid": 18074569283561933,
          "thumbnail_url": "https://scontent-lax3-1.cdninstagram.com/..."
        },
        {
          "media_id": 3844028826083372791,
          "media_fbid": 17955279509935029,
          "thumbnail_url": "https://scontent-lax3-1.cdninstagram.com/..."
        }
      ]
    },
    {
      "user": {
        "strong_id__": "41706552435",
        "pk": 41706552435,
        "pk_id": "41706552435",
        "fbid_v2": 17841441533073319,
        "third_party_downloads_enabled": 1,
        "can_hide_category": true,
        "can_hide_public_contacts": true,
        "id": "41706552435",
        "profile_pic_id": "3515614788425463673_41706552435",
        "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
        "is_verified": false,
        "username": "sciencex.physorg",
        "full_name": "Science X / Phys.org",
        "is_private": false,
        "has_anonymous_profile_picture": false,
        "latest_reel_media": 1775664429,
        "account_badges": [],
        "should_show_category": true,
        "category_id": "2233",
        "is_category_tappable": true,
        "should_show_public_contacts": false,
        "category": "Media/news company"
      },
      "media_previews": [
        {
          "media_id": 3870906408494091231,
          "media_fbid": 17951325804110134,
          "thumbnail_url": "https://scontent-lax3-2.cdninstagram.com/..."
        },
        {
          "media_id": 3870815828120322159,
          "media_fbid": 18195445549358591,
          "thumbnail_url": "https://scontent-lax3-2.cdninstagram.com/..."
        }
      ]
    }
  ],
  "status": "ok"
}
```

</details>

## Deprecated endpoints

Use the alternative named for each endpoint. Retired endpoints answer **410 Gone** and are never charged, see [Response codes](../response-codes.md). The rest still work and will be removed in a future version.

### <del><span class="http-method">GET</span> `/v2/user/medias`</del> { #get-v2usermedias .endpoint data-toc-label="/v2/user/medias" }

!!! warning
    Deprecated: may return 404 for existing accounts; use [`/g2/user/medias`](../gql/index.md#get-g2usermedias)

### <del><span class="http-method">GET</span> `/v2/user/followers`</del> { #get-v2userfollowers .endpoint data-toc-label="/v2/user/followers" }

!!! warning
    Use [`/g2/user/followers`](../gql/index.md#get-g2userfollowers). Get a user followers (one request required)

### <del><span class="http-method">GET</span> `/v2/user/videos`</del> { #get-v2uservideos .endpoint data-toc-label="/v2/user/videos" }

!!! warning
    Prefer using [`/v2/user/clips`](#get-v2userclips) or [`/v2/user/medias`](#get-v2usermedias) instead

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v2-user){ target=_blank } with 100 free requests.
