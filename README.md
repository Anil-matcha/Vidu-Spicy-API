# Vidu Spicy API: Vidu Q4 Spicy and Q3 Spicy

Python, curl and JavaScript examples for the [Vidu Spicy API](https://muapi.ai/vidu-spicy) on [Muapi](https://muapi.ai): text, image, reference and first-last frame video with bold looks, expressive motion and optional native audio.

[Get an API key](https://muapi.ai/access-keys) · [API reference](https://muapi.ai/docs/api-reference)

## Related Projects

- [Vidu Spicy API on Hugging Face](https://huggingface.co/Muapi/Vidu-Spicy-API)
- [Vidu-API](https://github.com/Anil-matcha/Vidu-API): the standard Vidu Q4, Q3 and Q2 endpoints
- [HappyWan-API](https://github.com/Anil-matcha/HappyWan-API): Python client for the HappyWan and HappyWan Spicy video endpoints
- [AI-Video-API](https://github.com/Anil-matcha/AI-Video-API): video generation models compared through one API
- [Image-to-Video-API](https://github.com/Anil-matcha/Image-to-Video-API): image-to-video capability guide and examples
- [muapi-cli](https://github.com/SamurAIGPT/muapi-cli): call Muapi models from the terminal
- [muapi-comfyui](https://github.com/SamurAIGPT/muapi-comfyui): ComfyUI nodes for Muapi models

## Endpoints

| Model | Endpoint |
|---|---|
| Vidu Q4 Spicy | [`vidu-q4-spicy-image-to-video`](https://muapi.ai/playground/vidu-q4-spicy-image-to-video) |
| Vidu Q4 Spicy | [`vidu-q4-spicy-reference-to-video`](https://muapi.ai/playground/vidu-q4-spicy-reference-to-video) |
| Vidu Q3 Pro Spicy | [`vidu-q3-pro-spicy-text-to-video`](https://muapi.ai/playground/vidu-q3-pro-spicy-text-to-video) |
| Vidu Q3 Pro Spicy | [`vidu-q3-pro-spicy-image-to-video`](https://muapi.ai/playground/vidu-q3-pro-spicy-image-to-video) |
| Vidu Q3 Pro Spicy | [`vidu-q3-pro-spicy-first-last-frames`](https://muapi.ai/playground/vidu-q3-pro-spicy-first-last-frames) |
| Vidu Q3 Turbo Spicy | [`vidu-q3-turbo-spicy-text-to-video`](https://muapi.ai/playground/vidu-q3-turbo-spicy-text-to-video) |
| Vidu Q3 Turbo Spicy | [`vidu-q3-turbo-spicy-image-to-video`](https://muapi.ai/playground/vidu-q3-turbo-spicy-image-to-video) |
| Vidu Q3 Turbo Spicy | [`vidu-q3-turbo-spicy-first-last-frames`](https://muapi.ai/playground/vidu-q3-turbo-spicy-first-last-frames) |

## Price per second of output

| Model | 360p | 540p | 720p | 1080p | 2K | 4K |
|---|---|---|---|---|---|---|
| Q4 Spicy | | $0.05175 | $0.10925 | $0.138 | $0.2185 | $0.4485 |
| Q3 Pro Spicy | $0.0575 | $0.0805 | $0.1725 | $0.184 | | |
| Q3 Turbo Spicy | $0.04025 | $0.046 | $0.069 | $0.092 | | |

Spicy is 15% above the matching standard [Vidu](https://muapi.ai/vidu) model. Check each model page for current rates.

## Quickstart

```bash
git clone https://github.com/Anil-matcha/Vidu-Spicy-API.git
cd Vidu-Spicy-API
pip install -r requirements.txt
export MUAPI_API_KEY=your_api_key_here
python examples/q3_text_to_video.py
```

### curl

```bash
curl -X POST https://api.muapi.ai/api/v1/vidu-q4-spicy-image-to-video \
  -H "Content-Type: application/json" \
  -H "x-api-key: $MUAPI_API_KEY" \
  -d '{"image_url": "https://example.com/first-frame.png", "prompt": "Slow push in.", "resolution": "720p", "duration": 5, "audio": true}'

curl https://api.muapi.ai/api/v1/predictions/REQUEST_ID/result -H "x-api-key: $MUAPI_API_KEY"
```

### JavaScript

```js
const headers = { "x-api-key": process.env.MUAPI_API_KEY, "Content-Type": "application/json" };
const res = await fetch("https://api.muapi.ai/api/v1/vidu-q3-pro-spicy-text-to-video", {
  method: "POST",
  headers,
  body: JSON.stringify({ prompt: "Neon-lit rooftop dance.", resolution: "720p", duration: 5 }),
});
const { request_id } = await res.json();
console.log(request_id);
```

## Request fields

| Field | Used by | Notes |
|---|---|---|
| `prompt` | all | Required for text-to-video and reference-to-video |
| `image_url` | image-to-video, first-last-frames | First frame |
| `last_image` | first-last-frames | Last frame |
| `images_list` | Q4 reference-to-video | Up to 15 images |
| `audios_list` | Q4 reference-to-video | Up to 3 voice clips |
| `resolution` | all | Q4: 540p to 4k. Q3: 360p to 1080p |
| `duration` | all | Q4: 3 to 16 seconds. Q3: 1 to 16 seconds |
| `aspect_ratio` | text and reference modes | 16:9, 9:16, 1:1, 4:3, 3:4 |
| `audio` | all | Synchronized sound |
| `webhook_url` | all | Optional callback |

Submitting returns `{"request_id": "...", "status": "processing"}`. A completed result has `status` `completed` and the video URL in `outputs`.

Content that breaks the [Muapi terms](https://muapi.ai/terms) is not allowed.
