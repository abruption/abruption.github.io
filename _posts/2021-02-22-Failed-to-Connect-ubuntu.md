---
title: Failed to connect to https://changelogs.ubuntu.com/meta-release-lts 오류 발생 시 해결법
author: abruption
date: 2021-02-22 11:19:00 +0900
categories: [Programming, Ubuntu]
tags: [Linux, Ubuntu, Azure]
---

최근 Azure for Student Plan에 가입해 우분투 서버를 하나 더 사용하게 됐으며, 18.03 LTS에서 20.04 LTS로 업그레이드한 뒤 자주 겪는 문제라 다시 발생하면 참고할 수 있도록 기록해 둔다.

<br />

![ERROR](/assets/img/sample/connect_error.png)

Ubuntu 서버에 로그인하면 위와 같은 문제가 나타나며, 아래 명령어로 해결할 수 있다고 한다.

~~~bash
sudo rm -f /var/lib/ubuntu-release-upgrader/release-upgrade-available 
sudo /etc/update-motd.d/91-release-upgrade
~~~

<br /> <br />

> 참고링크 : <https://askubuntu.com/questions/919441/failed-to-connect-to-http-changelogs-ubuntu-com-meta-release>
