---
title: "개인 인프라 운영기 ① 공개 웹을 Cloudflare Workers와 GitHub Pages로 나눴다"
description: "정적 블로그와 공개 채팅을 서로 다른 경로로 운영하고, 발행된 글만 하나의 피드로 연결한 이유를 정리했습니다."
author: abruption
categories: [Programming, Infrastructure]
tags: [cloudflare, workers, github-pages, jekyll, sqlite]
mermaid: true
---

[블로그](https://blog.abruption.dev/)에 글을 올리면 [공개 탐색기](https://chat.abruption.dev/)에서도 그 글을 찾아 질문할 수 있습니다. 예전에는 공개 탐색기와 색인 갱신 작업을 별도 서버에서 돌렸습니다. 지금은 블로그가 발행된 글 목록을 내보내고, Cloudflare Worker가 그 목록을 읽습니다. 질문을 받는 서비스가 블로그의 빌드나 개인 문서 저장소에 접근할 필요가 없어졌습니다.

## 공개 사이트마다 실행할 일을 정했다

| 서비스 | 지금 맡은 일 |
| --- | --- |
| [홈페이지](https://abruption.dev/) | Worker가 프로젝트 소개와 공개 가이드의 정적 파일을 제공합니다. |
| [여행 지도](https://travels.abruption.dev/) | 정적 페이지에서 Leaflet으로 항공 노선을 그립니다. |
| [결제 계산기](https://themore.abruption.dev/) | 계산기 화면과 환율 조회를 Worker에서 제공합니다. |
| [기술 블로그](https://blog.abruption.dev/) | GitHub Pages에서 Jekyll로 만든 글을 제공합니다. |
| [공개 탐색기](https://chat.abruption.dev/) | Worker가 공개 글을 검색하고, 찾은 내용을 바탕으로 대화 응답을 스트리밍합니다. |

홈페이지와 지도는 방문할 때마다 서버에서 화면을 조립할 이유가 없었습니다. 블로그도 기존 Jekyll 빌드로 충분했습니다. 반면 검색과 채팅은 요청을 받아 처리해야 합니다. 그래서 같은 도메인 아래에 있더라도 정적 파일을 제공하는 경로와 요청을 처리하는 경로를 나눴습니다. 공휴일 데이터처럼 정해진 시각에 갱신하면 되는 작업도 방문 요청과 별도로 돌립니다.

```mermaid
flowchart LR
    Reader["방문자"] --> Sites["홈페이지 · 여행 지도 · 계산기"]
    Reader --> Pages["GitHub Pages 블로그"]
    Reader --> Chat["공개 탐색기 Worker"]
    Pages --> Feed["발행된 글의 피드"]
    Feed --> Index["D1 · FTS5 색인"]
    Chat --> Index
    Chat --> Model["모델 응답 스트리밍"]
```

## 공개 탐색기는 블로그가 발행한 글만 읽는다

처음 탐색기를 만들 때도 개인 기록과 공개 글은 분리했습니다. [이전 글](https://github.com/abruption/abruption.github.io/blob/master/_posts/2026-10-19-public-blog-graph-chat.md) 이후에 바뀐 건 공개 쪽의 배포 위치와 색인 방식입니다. 이제 Pages를 빌드할 때 Jekyll이 실제로 발행한 글을 기준으로 피드를 만듭니다. Worker는 이 피드를 주기적으로 확인해 D1의 FTS5 색인을 갱신합니다. 초안이나 개인 Obsidian 문서를 탐색기가 직접 읽지는 않습니다.

색인이 항상 최신이라고 가정하면 글이 올라간 직후의 동작을 설명하기 어렵습니다. 피드 조회나 검증이 실패하면 새 목록으로 덮어쓰지 않고 직전 정상 색인을 유지합니다. 잠깐 새 글이 검색되지 않더라도 기존 글까지 한꺼번에 사라지는 것보다는 낫다고 봤습니다.

채팅은 색인과 또 다른 확인 지점입니다. 블로그가 열리고 검색까지 된다고 모델 응답도 나오리라는 보장은 없습니다. 공개 탐색기의 기존 서버 앱을 내린 뒤에는 화면이 열리는지, 글 검색과 그래프가 동작하는지, 한국어 응답 스트리밍이 끝까지 오는지를 각각 확인했습니다.

## 엣지로 옮긴 뒤에도 그대로 남긴 것

Worker로 옮긴 뒤 생긴 가장 큰 변화는 방문자가 공개 글을 찾는 경로에서 상시 서버를 하나 덜 거치게 됐다는 점입니다. 대신 Pages에 글을 올리는 시점과 Worker가 색인을 갱신하는 시점은 달라질 수 있습니다. 어떤 정보를 지금 보여줄 수 있고, 어디서 지연될 수 있는지부터 문서에 남겼습니다.

다음 편에서는 반대쪽을 다룹니다. 공개 피드에 올라가지 않는 개인 기록은 어떻게 검색하고, ChatGPT Dots가 제안한 변경은 어디까지 맡기는지 정리합니다.
