---
title: "개인 인프라 운영기 ① 서버를 내리고 공개 탐색기에 다시 물어봤다"
description: "기존 서버를 내린 뒤 검색과 답변을 확인했다. 블로그는 GitHub Pages에 두고 공개 탐색기를 Cloudflare Workers로 옮겼다."
author: abruption
date: 2026-12-09 09:00:00 +0900
categories: [Programming, Infrastructure]
tags: [cloudflare, workers, github-pages, jekyll, sqlite]
---

공개 탐색기를 옮기던 날에는 기존 서버 앱부터 내렸다. 둘 다 켜 두면 화면이 잘 열려도 어느 쪽에서 답한 건지 알기 어렵다. 서버를 끄고 [공개 탐색기](https://chat.abruption.dev/)에서 평소처럼 글을 검색했다. 그래프도 열어 보고 한국어로 질문을 던졌다. 답변이 끝까지 내려오는 것까지 보고 나서야 새 경로로 옮겼다고 할 수 있었다.

![게스트 화면의 공개 지식 그래프와 검색창]({{ '/assets/img/posts/personal-infrastructure-series/screenshots/public-explorer.webp' | relative_url }})
{: width="1440" height="783" }
*공개 탐색기*

## 글은 GitHub Pages에서, 질문은 Worker에서

[홈페이지](https://abruption.dev/)와 [여행 지도](https://travels.abruption.dev/)는 대부분 정적 파일이다. [더모아 계산기](https://themore.abruption.dev/)에는 환율 조회가 붙는다. 이 서비스들과 공개 탐색기는 Cloudflare Workers에 두고, [기술 블로그](https://blog.abruption.dev/)는 쓰던 Jekyll과 GitHub Pages에 남겼다. 블로그에 새 글을 올리는 일에 채팅 앱 배포까지 따라올 이유는 없었다.

<details>
  <summary>홈페이지, 여행 지도, 더모아 계산기, 블로그 화면</summary>
  <figure>
    <img src="{{ '/assets/img/posts/personal-infrastructure-series/screenshots/landing.webp' | relative_url }}" alt="개인 인프라 소개와 프로젝트·GitHub 버튼" width="1440" height="414" loading="lazy">
    <figcaption>홈페이지</figcaption>
  </figure>
  <figure>
    <img src="{{ '/assets/img/posts/personal-infrastructure-series/screenshots/travel-map.webp' | relative_url }}" alt="항공 노선 지도와 여행 통계" width="1440" height="783" loading="lazy">
    <figcaption>여행 지도</figcaption>
  </figure>
  <figure>
    <img src="{{ '/assets/img/posts/personal-infrastructure-series/screenshots/card-calculator.webp' | relative_url }}" alt="더모아 해외 결제 계산기와 통화별 추천 금액" width="1440" height="783" loading="lazy">
    <figcaption>더모아 계산기</figcaption>
  </figure>
  <figure>
    <img src="{{ '/assets/img/posts/personal-infrastructure-series/screenshots/tech-blog.webp' | relative_url }}" alt="기술 글 목록, 최근 글과 태그" width="1140" height="782" loading="lazy">
    <figcaption>기술 블로그</figcaption>
  </figure>
</details>

예전 서버는 블로그 글을 색인하고 질문에도 답했다. 지금은 Pages 빌드가 그때 발행할 글 목록으로 탐색기용 피드를 만든다. Worker는 피드를 주기적으로 가져와 D1의 SQLite FTS5 색인을 갱신한다. 질문이 들어오면 거기서 관련 글을 찾아 Claude Haiku의 답변을 스트리밍한다.

![GitHub Pages가 발행한 글을 Cloudflare Worker가 색인해 공개 탐색기에서 검색하는 구성]({{ '/assets/img/posts/personal-infrastructure-series/public-web.svg' | relative_url }})

방금 올린 글이 블로그에는 열리는데 검색창에서는 안 잡힐 수 있다. 그때는 블로그를 다시 배포하기 전에 피드에 그 글이 들어갔는지부터 본다. 피드에 있다면 다음은 색인이다. Worker가 피드를 읽지 못하거나 검증에 실패하면 지난번 색인을 계속 쓴다. 새 글 한 편이 늦게 잡히는 동안 이전 글은 계속 찾을 수 있다.

[처음 공개 탐색기를 만들었을 때](https://github.com/abruption/abruption.github.io/blob/master/_posts/2026-10-19-public-blog-graph-chat.md) 넣기로 한 자료는 공개 블로그 글뿐이었다. 옮긴 뒤에도 발행 전 초안이나 개인 Obsidian 볼트를 Worker가 직접 읽지 않는다. 글은 나오는데 답변만 중간에 끊긴다면 그때 살펴볼 곳은 피드나 색인보다 모델 호출 쪽이다.
