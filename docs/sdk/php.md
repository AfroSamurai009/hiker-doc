---
title: PHP
description: Call HikerAPI from PHP with cURL or Guzzle - a first request with error handling and paging through a list.
---

# PHP

There is no official PHP client. The API is plain HTTPS and JSON, so the cURL extension is enough. [Tell us](../support/contacts.md) if you need an SDK.

## A request { #using-the-api-with-php }

```php
<?php

function hikerGet(string $path, array $params): array
{
    $ch = curl_init("https://api.hikerapi.com" . $path . "?" . http_build_query($params));
    curl_setopt_array($ch, [
        CURLOPT_HTTPHEADER => ["x-access-key: " . getenv("HIKERAPI_TOKEN")],
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 30,
    ]);
    $body = curl_exec($ch);
    $status = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);

    if ($body === false || $status !== 200) {
        throw new RuntimeException("$path: HTTP $status");
    }
    return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
}

$user = hikerGet("/v1/user/by/username", ["username" => "cristiano"]);

echo "Username: " . $user["username"] . "\n";
echo "Followers: " . $user["follower_count"] . "\n";
```

## Pagination example

This uses `hikerGet` from the example above and reads at most three pages of a user's posts. Each page is one request.

```php
<?php

function userPosts(string $userId): array
{
    $posts = [];
    $params = ["user_id" => $userId];

    for ($i = 0; $i < 3; $i++) {
        $page = hikerGet("/g2/user/medias", $params);
        $posts = array_merge($posts, $page["response"]["items"]);

        if (empty($page["next_page_id"])) {
            break;
        }
        $params["next_page_id"] = $page["next_page_id"];
    }

    return $posts;
}

$posts = userPosts("173560420");
echo "Got " . count($posts) . " posts\n";
```

## Using Guzzle

```php
<?php

use GuzzleHttp\Client;

$client = new Client([
    "base_uri" => "https://api.hikerapi.com",
    "headers" => ["x-access-key" => getenv("HIKERAPI_TOKEN")],
    "timeout" => 30,
]);

$response = $client->get("/v1/user/by/username", [
    "query" => ["username" => "cristiano"],
]);

$user = json_decode($response->getBody(), true);
echo $user["follower_count"];
```

Guzzle throws an exception on a `4xx` or `5xx` answer by default.

See [API reference](../api-reference/index.md) for all endpoints and [Pagination](../guides/pagination.md) for the cursor of each one.
