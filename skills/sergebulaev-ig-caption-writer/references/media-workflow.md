# Instagram Media Publishing Workflow

Instagram requires media on every post. There is no text-only Instagram post:
the API rejects it. So the writer skills in this bundle produce the **caption,
hook, hashtags, and slide or shot plan**, and the **user supplies the image or
video file** and posts it in the Instagram app.

## Container rules (what the media list becomes)

| Media supplied | Becomes | Notes |
|---|---|---|
| 1 image (JPEG/PNG/WebP) | a single photo post | WebP auto-converts to JPEG |
| 2-10 images | a carousel, in list order | no mixed media, all images |
| 1 video (MP4/MOV) | a Reel by default | can also be posted as a Story |
| mixed images + video | rejected | keep a carousel to one kind of media |

## Media limits (publish-time)

| Item | Limit |
|---|---|
| Image formats | JPEG, PNG, WebP (WebP auto-converts to JPEG) |
| Image max size | 8 MB |
| Carousel items | 2-10 (API) |
| Reel duration | up to 3 min (180s); 5-90s eligible for the Reels tab |
| Reel/video size | 300 MB |
| Carousel video clip | up to 60s |
| Aspect ratio | 4:5 portrait to 1.91:1 landscape; 4:5 fills the feed best |
| Caption | 2,200 chars (first ~125 visible) |

## Handing over the post

Return the approved caption as a copy-paste block plus a reminder to attach the
media in the Instagram app, in slide order for a carousel. Instagram needs the
image or video, so the reminder is not optional.
