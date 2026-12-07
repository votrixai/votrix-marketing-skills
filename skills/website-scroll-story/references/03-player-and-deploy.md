# Threshold player, browser verification and deployment

## Player contract

Use [templates/chapter-story.js](../templates/chapter-story.js) with ordered scenes and forward and declared return sources in [templates/story.json](../templates/story.json). The template owns video state/input; the page owns copy, layout and fallback content.

States: idle → buffering → playing → idle, with an arrival cooldown. Camera/poster stays still below threshold. Normalize wheel units; accumulate the current direction only, resetting on direction change. Configure wheel threshold separately from touch distance, source duration, `playbackRate` and arrival cooldown. If the user says the tour feels slow, distinguish waiting for input, loading, camera travel and the arrival hold before choosing what to adjust. A requested playback-rate change changes camera travel time without lowering source quality or requiring a new upload; it does not fix network waiting. Use the same rate for forward and return movies, and check actual wall-clock playback and dropped frames at that rate. Keep the generic template default at 1; do not turn a project-specific 1.5× preference into a universal default. Discard busy input instead of queuing it. After arrival, reset input and suppress same-direction momentum until cooldown/quiet. A deliberate direction reversal must be accepted as a new gesture without requiring silence between every event; otherwise continuous trackpad input can be rejected indefinitely. Test reversal immediately after arrival as well as a slow gesture after a pause.

Keep the current view visible during loading. Prepare the next clip before leaving; show the new video only after its first decoded frame is presented. Let normal video playback run to `ended`, then hold its last frame. Avoid opacity crossfades between mismatched scene geometries. Buffering readiness is not determined by a fixed sleep: verify a continuous buffered range. Limit live video elements/decoders to the current view and neighboring legs. Downloading all files does not require decoding all movies at once.

Native `preload=auto` may suspend downloads after a byte budget before the entire duration is buffered. The supplied `prepareStoryCache()` helper uses a complete Blob for same-origin media, or an opaque full-response cache served by `templates/story-cache.js` for cross-origin movies without CDN CORS. Include that worker alongside the module. This permits normal video decoding from a completely downloaded asset without loading image sequences. Verify service-worker control and cache completion on the public origin. Without worker support, the template falls back to native streaming and a ready-state check; report slow-network limitations and retain the still-view option. Automatically enqueue every playable forward and reverse file on initialization, even if the viewer never leaves the opening chapter. Select one supported encoding per direction; compatibility alternatives are only downloaded when needed. Start with the first forward file and its return, then finish the remaining queue with two concurrent downloads. Promote requested/adjacent files ahead of queued distant files. Keep completed files cached for the entire tour; decoder release must neither delete a cached file nor cancel a shared download. Blob URLs remain valid until the tour is destroyed. Show completed/total file counts, active downloading and failures, without inventing byte percentages for opaque responses. Test cache/storage/CORS failures and expose a usable retry or declared native-streaming fallback; distinguish storage quota exhaustion (suggest a regular window or still gallery) from retryable network failures; never label an uncached stream as downloaded. Reduced-motion navigation may omit movie downloads.

Prepare the return leg during forward playback, and retain both adjacent directions while at rest. Use a separately encoded reverse/return movie (`returnMode: movie`, as in the sample manifest), or explicitly choose `returnMode: still`. For navigation that prioritizes immediate return, `returnMode: responsive` plays a ready reverse movie, otherwise switches to the previous approved still without blocking on a cold download. Declare this choice explicitly; forward transitions still play complete videos. A still return switches deliberately to an approved scene image; do not present it as a reverse camera movie. Reduced-motion uses still navigation. Explicit chapter buttons may choose a destination; wheel/touch always advances only one adjacent chapter. Disable navigation that would overlap an active transition.

Copy remains fixed in HTML and fades only at departure/arrival. No mouse-follow transform or delayed positional chasing. Keep a clear chapter counter, next/back controls, focus outlines, and keyboard navigation. Leave links/forms/dialog content usable; do not hijack their scroll or keystrokes. Reduced-motion and JS-disabled fallback should include chapter images and copy, not an empty video stage.

On network/decode/play failure, preserve the current chapter, remove the failed video, clear busy state and offer an actionable retry. Restore the prior view even if some new frames already displayed. Remove temporary media listeners/timers. If autoplay needs a user gesture, expose a play button. Time out stalled playback and recover; do not leave the site locked forever. Pause/resume safely across page visibility changes.

## Verification

Serve over local HTTP and use Playwright with the actual media sources. Do not equate mocked state tests with successful movie decoding.

- Below threshold: video time and camera view stay still while the feedback meter changes.
- At threshold: video presents advancing frames and reaches arrival without further input.
- One large wheel event, continuing momentum and busy touch events never skip an extra chapter. Fresh input after quiet time works.
- Each arrival matches the next departure. Copy changes once and never follows the pointer.
- Forward, declared backward behavior, chapter buttons, keyboard and mobile touch work.
- Without visiting other chapters, all browser-selected forward and reverse files finish downloading. Assert bounded concurrent downloads and first-pair priority.
- After all files are ready, traverse the entire tour in both directions and revisit distant chapters: no file is downloaded again, actual return-video frames advance, and the live decoder count remains bounded. Verify Cache API/service-worker behavior on the public origin as well as Blob downloads locally.
- Slow downloads keep truthful progress visible; failed downloads are reported and can be retried. Releasing a video must not cancel its shared download or evict its file.
- Cold-cache loading keeps the previous scene visible; no blank frame at handoff. Failed media/autoplay has a usable retry and no stuck state.
- Desktop, narrow mobile and reduced-motion layouts: readable copy, working controls, subject visible and no horizontal overflow.
- JS disabled: ordered images/copy remain readable. Console, assets, links and fonts load correctly.

Inspect dropped/presented video frames and loading timings when diagnosing stutter. Fix decoder pressure, source compatibility and buffering before changing visual quality. Distinguish a deliberate chapter hold from a stalled movie.

## Deploy

Check the current Votrix site limits, keep heavy media remote, and run:

```bash
votrix tools site deploy ./site --name <site-slug> --no-track
votrix tools site status <site-slug>
```

The current deployment archive limit is 10 MB. Preserve existing tracking choices. Verify public desktop/mobile playback after deployment and share the live URL with validation results and material limitations. Never claim only-local or mock-media tests verify the deployed movie.
