---
title: Go
description: Call HikerAPI from Go with the standard library - a first request with error handling and typed decoding, and paging through a list.
---

# Go

There is no official Go client. The API is plain HTTPS and JSON, so the standard library is enough. [Tell us](../support/contacts.md) if you need an SDK.

## A request { #using-the-api-with-go }

```go
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/url"
	"os"
	"time"
)

const api = "https://api.hikerapi.com"

var client = &http.Client{Timeout: 30 * time.Second}

// get calls an endpoint and decodes the JSON answer into out.
func get(path string, params url.Values, out any) error {
	req, err := http.NewRequest("GET", api+path+"?"+params.Encode(), nil)
	if err != nil {
		return err
	}
	req.Header.Set("x-access-key", os.Getenv("HIKERAPI_TOKEN"))

	resp, err := client.Do(req)
	if err != nil {
		return err
	}
	defer resp.Body.Close()

	if resp.StatusCode != http.StatusOK {
		return fmt.Errorf("%s: HTTP %d", path, resp.StatusCode)
	}
	return json.NewDecoder(resp.Body).Decode(out)
}

type User struct {
	Pk            json.Number `json:"pk"` // an ID: a number or a string
	Username      string      `json:"username"`
	FollowerCount int64       `json:"follower_count"`
}

func main() {
	var user User
	err := get("/v1/user/by/username", url.Values{"username": {"cristiano"}}, &user)
	if err != nil {
		panic(err)
	}
	fmt.Printf("%s: pk %s, %d followers\n", user.Username, user.Pk, user.FollowerCount)
}
```

Decode into structs, as above: counters as `int64`, IDs as `json.Number`. The API sends an ID as a number on some endpoints and as a string on others, and `json.Number` takes both without losing a digit. A `map[string]interface{}` turns every number into a `float64`, which rounds 19-digit media IDs, see [Instagram IDs](../guides/instagram-ids.md#big-numbers-in-javascript).

## Pagination example

This uses `get` from the example above and reads at most three pages of a user's posts. Each page is one request.

```go
type Post struct {
	Code      string `json:"code"`
	LikeCount int64  `json:"like_count"`
}

type PostsPage struct {
	Response struct {
		Items []Post `json:"items"`
	} `json:"response"`
	NextPageID string `json:"next_page_id"`
}

func userPosts(userID string) ([]Post, error) {
	var posts []Post
	params := url.Values{"user_id": {userID}}

	for i := 0; i < 3; i++ {
		var page PostsPage
		if err := get("/g2/user/medias", params, &page); err != nil {
			return posts, err
		}
		posts = append(posts, page.Response.Items...)
		if page.NextPageID == "" {
			break
		}
		params.Set("next_page_id", page.NextPageID)
	}
	return posts, nil
}
```

See [API reference](../api-reference/index.md) for all endpoints and [Pagination](../guides/pagination.md) for the cursor of each one.
