---
title: "개인 인프라 운영기 ③ 로그인 화면의 200은 어디까지 알려줄까"
description: "Uptime Kuma가 검사하고 Worker가 상태 페이지를 보여준다. 초록불과 백업 성공 로그로 어디까지 확인할 수 있는지 돌아봤다."
author: abruption
date: 2026-12-09 09:02:00 +0900
categories: [Programming, Infrastructure]
tags: [observability, uptime-kuma, cloudflare, tailscale, backup]
---

인증이 걸린 앱의 첫 주소를 모니터에 넣은 적이 있다. 요청이 로그인 화면으로 넘어갔고 거기서 HTTP 200이 돌아왔다. 대시보드에 초록불이 켜졌다. 나중에 보니 그 검사로 알 수 있었던 건 프록시와 로그인 화면이 응답했다는 데까지였다. 로그인 뒤에서 앱이 응답하는지는 거기까지 들어가 봐야 알 수 있었다.

지금 나는 두 화면을 따로 열어 본다. [리소스 모니터](https://monitor.abruption.dev/)에는 한국과 미국의 OCI 서버 두 대, 그리고 Mac 두 대가 보낸 CPU·메모리·디스크 사용량이 나온다. [공개 상태 페이지](https://status.abruption.dev/)에는 Uptime Kuma가 검사한 서비스 상태와 가동률이 나온다. 서버 메모리가 넉넉한 건 첫 화면에서 알 수 있다. 로그인 뒤의 앱까지 제대로 열리는지에 답하려면 그 앱을 확인하는 검사가 필요하다. 두 화면의 수치를 굳이 점수 하나로 합치지 않은 이유다.

![공개 리소스 요약과 장비별 CPU·메모리 지표]({{ '/assets/img/posts/personal-infrastructure-series/screenshots/resource-monitor.webp' | relative_url }})
{: width="1440" height="783" }
*리소스 모니터*

![서비스별 가동 상태와 24시간 가동률]({{ '/assets/img/posts/personal-infrastructure-series/screenshots/public-status.webp' | relative_url }})
{: width="1440" height="783" }
*공개 상태 페이지*

![장비 수집기와 Uptime Kuma가 Worker에 각각 요약을 보내고, 내부 관리와 백업을 공개 화면에서 분리한 구성]({{ '/assets/img/posts/personal-infrastructure-series/operations-and-monitoring.svg' | relative_url }})

## 상태 페이지는 열리는데 검사 결과가 안 올 때

두 화면 모두 Cloudflare Worker가 내보낸다. 공개 상태 페이지를 옮긴 뒤에도 서비스 검사와 알림은 Kuma가 맡는다. Worker는 D1에 들어온 공개 요약을 읽어 화면을 만들고, 일부 Kuma API는 여전히 서버 쪽 경로를 쓴다. 화면이 열린다는 것만으로 검사 결과가 계속 들어온다고 볼 수는 없다.

그래서 새 결과가 한동안 들어오지 않으면 초록불을 그대로 두지 않고 지연이나 미확인으로 표시한다. 검사 결과가 실패로 들어온 경우와 결과 자체가 들어오지 않는 경우에는 먼저 확인할 곳이 다르다. 상세 로그와 운영 작업은 인증이 필요한 곳에 두고, 서버에 들어갈 때는 Tailscale을 쓴다.

## 백업이 끝나면 스냅샷을 연다

백업은 Restic으로 Cloudflare R2에 보낸다. 로그에는 성공이라고 찍혀도 새로 추가한 서비스의 데이터나 DB 사본까지 들어갔는지는 알 수 없다. 그래서 스냅샷 목록을 열어서 찾던 파일이 있는지 본다. 파일을 찾았으면 그 사본이 들어갔다는 데까지 확인한 셈이다. 서비스를 실제로 되살릴 수 있는지는 복원 시험에서 확인할 일이다.
