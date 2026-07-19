# Đặc tả hình minh họa Bài 15

## Hình 15.1 — HTTP pipeline

Intent→URI/request→transport/TLS→status/headers→bytes/UTF8→JSON shape→model→repository→state→UI. Mỗi stage có failure bubble riêng.

## Hình 15.2 — Status-before-parse tree

Transport error branch; response then expected success codes; success body parsing; non-success typed status/error-body optional. 500 HTML không đi jsonDecode success.

## Hình 15.3 — Cache architecture

UI/Controller→Repository phối hợp Remote API và Local Cache, returns fresh/stale/error. Nhãn single boundary, fetchedAt/ETag.

## Hình 15.4 — Request race

A cũ và B mới, B response accepted, A crossed out by generation. Distinguish ignoring response from cancellation.

## Hình 15.5 — Retry timeline

Attempts 1–3 với exponential gaps/jitter, branches stop on 400/401/invalid data and retry on selected transient/5xx/429 policy.

## Hình 15.6 — ETag

200 body+ETag cached; next request If-None-Match; 304 uses cache. Missing cache+304 error branch. Xuất SVG/PNG 1600×900, font ≥24 px, alt text/security labels đầy đủ.
