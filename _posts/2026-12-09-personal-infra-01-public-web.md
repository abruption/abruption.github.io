---
title: "개인 인프라 운영기 ① 서버를 내린 뒤에도 블로그 챗봇은 답해야 했다"
description: "공개 탐색기를 Cloudflare Workers로 옮기고, GitHub Pages가 실제로 발행한 글만 검색에 넣었다."
author: abruption
date: 2026-12-09 09:00:00 +0900
categories: [Programming, Infrastructure]
tags: [cloudflare, workers, github-pages, jekyll, sqlite]
---

공개 탐색기를 Cloudflare Workers로 옮긴 날, 먼저 기존 서버 앱부터 내렸다. 두 앱이 같이 떠 있으면 새 경로로 들어간 건지 예전 서버가 여전히 답한 건지 헷갈린다. [공개 탐색기](https://chat.abruption.dev/)에서 검색을 해보고, 그래프를 열고, 한국어 답변이 끝까지 오는 걸 확인했다. 주소가 그대로라는 건 세 가지 중 어느 것도 보장해 주지 않는다.

## 홈페이지와 블로그는 이미 잘 돌아가고 있었다

[홈페이지](https://abruption.dev/)와 [여행 지도](https://travels.abruption.dev/)는 대부분 정적 파일이다. [더모아 계산기](https://themore.abruption.dev/)는 여기에 환율 조회가 붙는다. 이쪽은 Cloudflare Workers에 두고, [기술 블로그](https://blog.abruption.dev/)는 쓰던 Jekyll과 GitHub Pages에 그대로 뒀다. 블로그 글을 올릴 때마다 채팅 서버를 따로 배포할 이유는 없었다.

예전에는 서버에서 공개 글을 색인하고 같은 서버가 질문도 받았다. 옮기면서 이 연결을 끊었다. Pages 빌드 때 **실제로 발행한 글 목록**에서 피드를 만들고, Worker가 그걸 주기적으로 읽어 D1의 SQLite FTS5 색인을 갱신한다. 질문이 오면 그 색인에서 글을 찾고, Claude Haiku 응답을 스트리밍한다.

![GitHub Pages가 발행한 글을 Cloudflare Worker가 색인해 공개 탐색기에서 검색하는 구성]({{ '/assets/img/posts/personal-infrastructure-series/public-web.svg' | relative_url }})

## 피드를 못 읽었다고 검색 결과를 비우지 않는다

발행 버튼을 누른 시각과 탐색기에서 검색되기 시작하는 시각은 다르다. 예를 들어 방금 올린 글이 블로그에는 열리는데 검색에는 안 나올 수 있다. 이때 블로그 배포를 다시 돌리기 전에 피드와 색인이 갱신됐는지부터 본다. 피드를 못 읽거나 검증에 실패하면 직전 색인을 그대로 쓴다. 새 글 하나가 늦게 나오는 건 괜찮지만, 그 일로 지난 글까지 한꺼번에 사라지는 건 곤란하다.

[처음 공개 탐색기를 만든 글](https://github.com/abruption/abruption.github.io/blob/master/_posts/2026-10-19-public-blog-graph-chat.md)에서도 자료 범위는 블로그에 공개한 글뿐이었다. 배포 위치와 모델을 바꾼 뒤에도 그건 그대로다. 발행하지 않은 초안이나 개인 Obsidian 볼트를 Worker가 직접 읽지 않는다.

서버를 옮긴 뒤 확인할 것도 분명해졌다. 새 글이 안 잡히면 피드와 색인을 보고, 글은 찾는데 답변이 중간에 끊기면 모델 호출 쪽을 본다. 두 경우 모두 화면은 멀쩡하게 열릴 수 있다.
