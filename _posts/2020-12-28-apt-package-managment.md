---
title: Ubuntu apt-get 업데이트 중 The following packages have been kept back 오류 해결법
author: abruption
date: 2020-12-28 21:50:00 +0900
categories: [Programming, Ubuntu]
tags: [Ubuntu, apt, package-management]
---

## The following packages have been kept back 오류 해결법

~~~bash
$ apt-get update && apt-get upgrade
...
The following packages have been kept back:
  gimp gimp-data libgegl-0.0-0 libgimp2.0
~~~

간혹 apt-get update && apt-get upgrade를 실행하면 위와 같은 메시지와 함께 업그레이드가 진행되지 않을 수 있다. 설치된 패키지의 종속성이 바뀌어 업그레이드에 새 패키지 설치가 필요한 경우에 이 메시지가 나타난다.

<br/>

**이 경우에는 `sudo apt-get --with-new-pkgs upgrade` 명령어를 입력하여 해결하면 된다.**
<br />

>검색하다보면 `apt-get dist-upgrade`로도 가능하다고 하는데 일반적인 환경에서는 위험할 수 있다고 한다.

<br/><br/>

<https://qastack.kr/ubuntu/601/the-following-packages-have-been-kept-back-why-and-how-do-i-solve-it>