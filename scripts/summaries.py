"""One-line descriptions of the live endpoints, for the reference pages.

The OpenAPI spec is written for the API explorer: many of its summaries
are a function name ("User By Id"), a warning ("Attention! ...") or a
migration note. The reference needs one plain line that says what the
endpoint returns. generate_docs.py shows the line here first and the
spec's own text under it, and stops when a live endpoint has no line.

Write what the call returns, start with the thing returned, no period.
"""

SUMMARIES = {
    # Users
    "/v1/user/by/username": "Profile by username",
    "/v1/user/by/id": "Profile by user ID",
    "/v1/user/by/url": "Profile by profile URL",
    "/v1/user/about": (
        '"About this account" panel: country, date joined, former usernames'
    ),
    "/v1/user/followers/chunk": "Followers of a user, one page per call",
    "/v1/user/following/chunk": "Accounts a user follows, one page per call",
    "/v1/user/search/followers": "Search among the followers of a user",
    "/v1/user/search/following": "Search among the accounts a user follows",
    "/v1/user/clips/chunk": "Reels of a user, one page per call",
    "/v1/user/medias/pinned": "Pinned posts of a user",
    "/v1/user/tag/medias/chunk": "Posts a user is tagged in, one page per call",
    "/v2/user/by/username": "Profile by username, as Instagram's full JSON",
    "/v2/user/by/id": "Profile by user ID, as Instagram's full JSON",
    "/v2/userstream/by/username": (
        "Profile by username, in the streamed format of the Instagram app"
    ),
    "/v2/userstream/by/id": (
        "Profile by user ID, in the streamed format of the Instagram app"
    ),
    "/a2/user": "Profile by username from Instagram's legacy web API",
    "/v2/user/following": "Accounts a user follows, one page per call",
    "/v2/user/clips": "Reels of a user, one page per call",
    "/v2/user/tag/medias": "Posts a user is tagged in, one page per call",
    "/v2/user/stories": "Active stories of a user by user ID",
    "/v2/user/stories/by/username": "Active stories of a user by username",
    "/v2/user/highlights": "Story highlights of a user by user ID",
    "/v2/user/highlights/by/username": "Story highlights of a user by username",
    "/v2/user/suggested/profiles": "Accounts Instagram suggests next to a profile",
    "/v2/user/explore/businesses/by/id": (
        "Recommended accounts in the business category of a user"
    ),
    "/gql/user/medias": "Posts of a user, one page per call",
    "/gql/user/clips": "Reels of a user, one page per call, optionally by views",
    "/gql/user/reposts": "Posts a user has reposted, one page per call",
    "/gql/user/followers/chunk": "Followers of a user, one page per call",
    "/gql/user/following/chunk": "Accounts a user follows, one page per call",
    "/gql/user/about": (
        '"About this account" panel: country, date joined, former usernames'
    ),
    "/gql/user/highlights": "Story highlights of a user from Instagram's web API",
    "/gql/user/stories": "Active stories of a user from Instagram's web API",
    "/gql/user/stories/typed": "Active stories of a user as typed objects",
    "/gql/user/web_profile_info": (
        "Profile by user ID from Instagram's web profile request"
    ),
    "/g2/user/medias": "Posts of a user, one page per call",
    "/g2/user/posts": "Posts of a user by username from Instagram's web API",
    "/g2/user/clips": "Reels of a user from Instagram's web API",
    "/g2/user/reposts": "Posts a user has reposted, from Instagram's web API",
    "/g2/user/tagged": "Posts a user is tagged in, from Instagram's web API",
    "/g2/user/followers": "Followers of a user, one page per call",
    "/g2/user/following": "Accounts a user follows, one page per call",
    "/g2/user/followers/search": (
        "Search among the followers of a user, with pagination"
    ),
    "/g2/user/following/search": (
        "Search among the accounts a user follows, with pagination"
    ),
    # Posts and reels
    "/v1/media/by/id": "Post or reel by media ID",
    "/v1/media/by/code": "Post or reel by shortcode",
    "/v1/media/by/url": "Post or reel by URL",
    "/v1/media/user": "Author of a post",
    "/v1/media/likers": "Accounts that liked a post",
    "/v1/media/comments/chunk": "Comments of a post, 15 per page",
    "/v1/media/insight": "Counters of a post: likes, comments, saves",
    "/v1/media/oembed": "Embed data of a post by URL: author, title, HTML, thumbnail",
    "/v1/media/pk/from/code": "Convert a shortcode to a media ID",
    "/v1/media/pk/from/url": "Convert a post URL to a media ID",
    "/v1/media/code/from/pk": "Convert a media ID to a shortcode",
    "/v2/media/info/by/id": "Post or reel by media ID, as Instagram's full JSON",
    "/v2/media/info/by/code": "Post or reel by shortcode, as Instagram's full JSON",
    "/v2/media/info/by/url": "Post or reel by URL, as Instagram's full JSON",
    "/v2/media/likers": "Accounts that liked a post",
    "/v3/media/likers": "Accounts that liked a post, ranked, about 200 at most",
    "/v2/media/comments": "Comments of a post, 15 per page",
    "/v2/media/comments/replies": "Replies to a comment",
    "/v2/media/comments/infos": (
        "Comment counts and preview comments of up to 10 posts"
    ),
    "/v2/media/comment/offensive": (
        "Check whether Instagram treats a comment text as offensive"
    ),
    "/v2/media/template": "Template of a reel and the reels made from it",
    "/gql/media/likers": "Accounts that liked a post, without pagination",
    "/gql/media/usertags": "Accounts tagged in up to 10 posts",
    "/gql/media/clips_metadata": "Audio and music info of up to 10 reels",
    "/gql/comment/likers/chunk": "Accounts that liked a comment, one page per call",
    "/g2/media/comments": "Comments of a post from Instagram's web API",
    # Stories and highlights
    "/v1/user/stories": "Active stories of a user by user ID",
    "/v1/user/stories/by/username": "Active stories of a user by username",
    "/v1/story/by/id": "Story by ID",
    "/v1/story/by/url": "Story by URL",
    "/v1/story/download": "Photo or video file of a story, by story ID",
    "/v1/story/download/by/url": "Story file by the URL of the media file",
    "/v1/story/download/by/story/url": "Story file by the URL of the story",
    "/v2/story/by/id": "Story by ID, as Instagram's full JSON",
    "/v2/story/by/url": "Story by URL, as Instagram's full JSON",
    "/v1/user/highlights": "Story highlights of a user by user ID",
    "/v1/user/highlights/by/username": "Story highlights of a user by username",
    "/v1/highlight/by/url": "Highlight with its stories, by URL",
    "/v2/highlight/by/id": "Highlight with its stories, by ID",
    "/gql/highlight/by/id": "Highlight with its stories, from Instagram's web API",
    # Search
    "/gql/topsearch": "Search accounts and posts by keyword, in one ranked list",
    "/v1/search/users": "Search accounts by keyword",
    "/v2/fbsearch/accounts": "Search accounts by keyword, with pagination",
    "/v3/fbsearch/accounts": "Search accounts by keyword, with pagination",
    "/v1/search/hashtags": "Search hashtags by keyword",
    "/v2/search/hashtags": "Search hashtags by keyword, with pagination",
    "/v1/fbsearch/topsearch/hashtags": (
        "Search hashtags through Instagram's top search"
    ),
    "/v1/search/music": "Search audio tracks by keyword",
    "/v2/search/music": "Search audio tracks by keyword, with pagination",
    # Share links
    "/v1/share/by/url": "Resolve a story or highlight share link to its ID",
    "/v1/share/by/code": "Resolve the code of a story or highlight share link",
    "/v1/share/reel/by/url": "Resolve a share link of a reel",
    # Hashtags
    "/v1/hashtag/by/name": "Hashtag by name: ID and number of posts",
    "/v2/hashtag/by/name": "Hashtag by name, as Instagram's full JSON",
    "/g2/hashtag/medias": "Posts with a hashtag, ranked the way the app shows them",
    # Audio
    "/v2/track/by/id": "Audio track and the reels that use it, by track ID",
    "/v2/track/by/canonical/id": (
        "Audio track and the reels that use it, by canonical ID"
    ),
    "/v2/track/stream/by/id": (
        "Audio track and its reels, in the streamed format of the app"
    ),
    # Places
    "/v1/location/by/id": "Place by ID, without coordinates",
    "/v1/location/search": "Places near a point, by latitude and longitude",
    "/v1/location/medias/top": "Top posts from a place",
    "/v1/location/medias/top/chunk": "Top posts from a place, one page per call",
    "/v1/location/medias/recent": "Recent posts from a place",
    "/v1/location/medias/recent/chunk": (
        "Recent posts from a place, one page per call"
    ),
    "/v1/location/guides": "Guides that mention a place",
    "/v2/location/search": "Search places by name",
    "/g2/location/by/id": "Place by ID: name, coordinates, category, description",
    "/g2/location/web/by/id": (
        "Place by ID from Instagram's web API: category, coordinates, hours"
    ),
    # Shops
    "/v1/shop/storefront": "Shop of an account: collections and first products",
    "/v1/shop/products/by_collection/chunk": (
        "Products of a shop collection, one page per call"
    ),
    "/v1/shop/about": '"About this shop": seller name, address, contacts',
    # Account
    "/sys/balance": "Requests and money left on your account, and your rate limit",
}
