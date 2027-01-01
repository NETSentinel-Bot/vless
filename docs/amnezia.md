<!-- link-status:start -->
[![Home](https://img.shields.io/badge/%E2%86%90_Home-C39026?style=flat-square)](../README.md) ![links](https://img.shields.io/badge/links-5%2F5-966600?style=flat-square) ![checked](https://img.shields.io/badge/checked-01_Jan_2027-966600?style=flat-square) [![Link Status](https://img.shields.io/badge/Link_Status-View-C39026?style=flat-square)](link-status.md)
<!-- link-status:end -->

## Amnezia

> [!NOTE]
>
> In addition to [Amnezia], you can also use most of these warp configurations within the [WgTunnel] client.
>
> Some details about using the free [ProtonVPN] service in Amnezia are written at the beginning of this Readme file.
>
> [🗺 Go Back to Contents](../README.md#table-of-contents)
>
> <br/>

<br/>

### Proton & windscribe VPN WireGuards

**🇨🇭WIND#1**

```ballerina
# Name = 🇨🇭Wind1-Zurich-Switzerland
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
PublicKey = G7LkwWk08Ase/Wi9mnOW77brNBC0vTCemvy1IW1nlV4=
Endpoint = 89.187.165.99:65142
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇸🇬WIND#2**

```ballerina
# Name = 🇸🇬Wind2-Singapore
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
DNS = 76.76.2.5, 10.255.255.3, 1.1.1.1, 8.8.8.8, 185.228.168.9, 2606:1a40::5, 2606:4700:4700::1111
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
Endpoint = 103.107.198.228:65142
PublicKey = tJa6iPx6mpOktn5KoalMslWcpg6pRUdVx3bKDi3wtDg=
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇬🇧WIND#3**

```ballerina
# Name = 🇬🇧Wind3-Edinburgh-UnitedKingdom
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
Endpoint = 193.36.118.228:65142
PublicKey = bGn6yuCFQWWF8+ZMGlJ0M6+IJRlkLXn0/UI/mvIyYwQ=
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇮🇸WIND#4**

```ballerina
# Name = 🇮🇸Wind4-Reykjavik-Iceland
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
Endpoint = 185.165.170.3:65142
PublicKey = ua7TUXkcSiiHeTyCok5b3PX9DkJ4l5yVvGlSmJ34WU8=
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇮🇸WIND#5**

```ballerina
# Name = 🇮🇸Wind5-Reykjavik-Iceland
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
PublicKey = ua7TUXkcSiiHeTyCok5b3PX9DkJ4l5yVvGlSmJ34WU8=
Endpoint = 185.165.170.3:80
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇰🇪WIND#6**

```ballerina
# Name = 🇰🇪Wind6-Nairobi-Kenya
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
Endpoint = 45.138.86.228:65142
PublicKey = S/qPJPWnfwfb1pWIcKN8FH71j5dFt9eH2KbEeU1+QlE=
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇵🇦WIND#7**

```ballerina
# Name = 🇵🇦Wind7-Panama
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
Endpoint = 138.186.142.204:65142
PublicKey = 3L8yhe+v7TzBeesOFxSdU2VUa8FG4PTuoiiUoV7DAGY=
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇿🇦WIND#8**

```ballerina
# Name = 🇿🇦Wind8-Johannesburg-SouthAfrica
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
Endpoint = 197.242.159.229:65142
PublicKey = Nh5LEJT44xbuvTQnv3OZ0bXi09BFXV4SBB1XVMI12Ec=
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇦🇺WIND#9**

```ballerina
# Name = 🇦🇺Wind9-Melbourne-Victoria
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
Endpoint = 116.206.228.180:65142
PublicKey = r5BDU0T+VGZU6I+zuF3vlGrdORtgNvLhY08gQxrFRCw=
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇧🇦WIND#10**

```ballerina
# Name = 🇧🇦Wind10-NoviTravnik-Bosnia
[Interface]
PrivateKey = cIq+3tcHVT7gRMl4kIv0WE68ERiTmDtA7rhyHhLJ/mg=
Address = 100.80.234.177/32
MTU = 1280
Jc = 5
Jmin = 10
Jmax = 50
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x858000010001000000000669636c6f756403636f6d0000010001c00c000100010000105a00044d583737>

[Peer]
Endpoint = 185.99.3.25:65142
PublicKey = 6oMHpHHL3pq6Pdr2HoDRYuyjcyQGxfQaSRQR+HPyvgc=
AllowedIPs = 0.0.0.0/0, ::/0
PresharedKey = N/gfMZSjvP8mbXfVP2hnD5CX8BkGvOyheJ67mCpD+QQ=
PersistentKeepalive = 30
```

<br/>

**🇨🇭PROTON#8** [[ProtonVPN]]

```ballerina
# Name = 🇨🇭Switzerland8
[Interface]
PrivateKey = SH+1s4RNpEdrrvQPj+i3jkPGQ9lKSCmdU/wyftusW3c=
Address = 10.2.0.2/32, 2a07:b944::2:2/128
DNS = 10.2.0.1, 2a07:b944::2:1
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = n+45suXZtI1+TuZWtCnzGkXNBCgJB3wFZYIlBltpORM=
Endpoint = 149.88.27.235:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇳🇴PROTON#8**

```ballerina
# Name = 🇳🇴Norway8
[Interface]
PrivateKey = cBBgdN9rEzwBub89yuw7cXmoVySgdAW2xjEPx5xOmEc=
Address = 10.2.0.2/32, 2a07:b944::2:2/128
DNS = 10.2.0.1, 2a07:b944::2:1
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = Ij0q4D/YkXhxpK4p9sCeRxM6BmWGgkywRlFELLwW9xQ=
Endpoint = 95.173.205.160:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇨🇦PROTON#31**

```ballerina
# Name = 🇨🇦Canada31
[Interface]
PrivateKey = ICir51EPUF8Gzi1QaPiOFPXo3uM/2M1NHc3TeI6njFA=
Address = 10.2.0.2/32, 2a07:b944::2:2/128
DNS = 10.2.0.1, 2a07:b944::2:1
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = 358uOGHHss6pUT5v2enBtybHCun3iyH/l7g1t9BVfgo=
Endpoint = 195.242.214.162:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
```

<br/>

**🇨🇦PROTON#8**

```ballerina
# Name = 🇨🇦Canada8
[Interface]
PrivateKey = qNv1T8m0Xsf1dD8LHkWmQ92qGV3j5mdfXTYT934FW2Q=
Address = 10.2.0.2/32, 2a07:b944::2:2/128
DNS = 10.2.0.1, 2a07:b944::2:1
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = xw17Os6trr64hGzsWUPLYEkfDVcqxhAjp1xZ+RTSUnA=
Endpoint = 149.22.82.28:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
```

<br/>

**🇲🇽PROTON#16**

```ballerina
# Name = 🇲🇽Mexico16
[Interface]
PrivateKey = GNzjEb98dCnbjUMaSnhR5UzIl+AUdwRf47HdRYr1H2w=
Address = 10.2.0.2/32
DNS = 10.2.0.1
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = mkI+cC9ggzfMdZy1cl3Fl01gPJJxsLXjshXAN8EedQ8=
Endpoint = 84.20.27.53:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
```

<br/>

**🇺🇸PROTON#4**

```ballerina
# Name = 🇺🇸USA4
[Interface]
PrivateKey = gBAy3+3kvvlIIddbFBNB+CxJa+oYv3Z2TAMkArD+bVk=
Address = 10.2.0.2/32, 2a07:b944::2:2/128
DNS = 10.2.0.1, 2a07:b944::2:1
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = g0gQj1lhsEuyJcJlzVyjq7aQmtC+/ca05vqOqvCQ/zI=
Endpoint = 146.70.230.130:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
```

<br/>

**🇸🇬PROTON#15**

```ballerina
# Name = 🇸🇬Singapore15
[Interface]
PrivateKey = 0Nua7l5PfsUNwPxkwyjcFOvUN5lQxilHRCFGDLSFwm0=
Address = 10.2.0.2/32
DNS = 10.2.0.1
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = LzDybSqRbDLpmigYBYbCHyh9fMfphvcEYpV39GvTgE4=
Endpoint = 103.216.221.69:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
```

<br/>

**🇮🇷FREEWARP#1** [[UWG?]]

```Elixir
# Name = 🇮🇷NSCL
[Interface]
PrivateKey = ICNoc3nF9fYofJG05tF1EigojRlaDJZHLD+vdan3/2U=
Address = 172.16.0.2/32,2606:4700:110:8a8e:f20a:b5e4:9718:e5f4/128
DNS = 1.1.1.1, 1.0.0.1, 8.8.8.8, 8.8.4.4, 208.67.222.222, 2606:4700:4700::1111
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = wire.nscl.ir:878
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇮🇷FREE#2**

```Elixir
# Name = 🇮🇷Iran2
[Interface]
PrivateKey = IFAQ7p23h6BtKAdeNzgTlwL9z/CU3gkCwKCHrC+Tbm8=
Address = 172.16.0.2/32, 2606:4700:110:860b:d2c5:3724:cbd3:a49c/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 8.6.112.234:859
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇮🇷FREE#3**

```Elixir
# Name = 🇮🇷Iran3
[Interface]
PrivateKey = EJft/sa5Qp9QlzxbCbQp8Dv4uuEmHuT8VHUF+xVDBWg=
Address = 172.16.0.2/32, 2606:4700:110:8613:9b6a:2d5f:c394:7170/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 8.6.112.228:1843
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

<br/>

**🇮🇷FREE#4**

```Elixir
# Name = 🇮🇷Iran4
[Interface]
PrivateKey = KNOyCvJdN4OrgWjcGyyuGcF+3zNBuZKn2xGnmPhViEM=
Address = 172.16.0.2/32, 2606:4700:110:8547:ad6a:a8c2:9d64:ced7/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 8.6.112.224:8886
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇮🇷FREE#5**

```Elixir
# Name = 🇮🇷Iran5
[Interface]
PrivateKey = YGRLyk7kvdEaSHCtC4l5Kftv3G0r/GjTUTnvjbX+HHw=
Address = 172.16.0.2/32, 2606:4700:110:85a2:e6f:5959:16a2:fb15/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 188.114.97.5:3581
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇮🇷FREE#6**

```Elixir
# Name = 🇮🇷Iran6
[Interface]
PrivateKey = 0NTro6gZRH9GbymtmBT5i+MYbVIeR6Gr6AaaAyEzeWs=
Address = 172.16.0.2/32, 2606:4700:110:84be:e544:8f1a:7bc1:b606/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 188.114.97.3:500
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇮🇷FREE#7**

```Elixir
# Name = 🇮🇷Iran7
[Interface]
PrivateKey = YInaP0Hiqmck/cw8SBS10u9lRllschkRVHUueMKXHHs=
Address = 172.16.0.2/32, 2606:4700:110:8b97:3e35:240d:810f:567e/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 188.114.97.6:894
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇮🇷FREE#8**

```Elixir
# Name = 🇮🇷Iran8
[Interface]
PrivateKey = uMrKnWNg+LPS9KT8JqFoWpeWsSrb4y87tNLuZxaoKGA=
Address = 172.16.0.2/32, 2606:4700:110:8bf1:1bbd:4223:44a1:eff6/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 188.114.97.64:859
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇮🇷FREE#9**

```Elixir
# Name = 🇮🇷Iran9
[Interface]
PrivateKey = KNOyCvJdN4OrgWjcGyyuGcF+3zNBuZKn2xGnmPhViEM=
Address = 172.16.0.2/32, 2606:4700:110:8547:ad6a:a8c2:9d64:ced7/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 8.6.112.253:854
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

<br/>

**🇮🇷FREE#10**

```Elixir
# Name = 🇮🇷Iran10
[Interface]
PrivateKey = cLa+KXAoSz7/TLB+MfSK8HIrWA4npfVjOyLrSnnHT3c=
Address = 172.16.0.2/32, 2606:4700:110:86b8:11c6:dfd6:102f:c44d/128
DNS = 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, 2606:4700:4700::1001
MTU = 1280
Jc = 4
Jmin = 40
Jmax = 70
S1 = 0
S2 = 0
S3 = 0
S4 = 0
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x123401000001000000000000076578616d706c6503636f6d0000010001>

[Peer]
PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=
Endpoint = 8.6.112.128:1070
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 30
```

**🇳🇱Amsterdam#MMKZ**

```yaml
# Name = 🇳🇱MMKz
[Interface]
PrivateKey = KP56/mob9FJqpLIN2XNzmQBCyKeAPkhni9Te+ZS7OlI=
Address = 10.2.0.2/32, 2a07:b944::2:2/128
DNS = 10.2.0.1, 2a07:b944::2:1
MTU = 1476
Jc = 4
Jmin = 40
Jmax = 70
H1 = 1
H2 = 2
H3 = 3
H4 = 4
I1 = <b 0x494e56495445207369703a626f624062696c6f78692e636f6d205349502f322e300d0a5669613a205349502f322e302f55445020706333332e61746c616e74612e636f6d3b6272616e63683d7a39684734624b3737366173646864730d0a4d61782d466f7277617264733a2037300d0a546f3a20426f62203c7369703a626f624062696c6f78692e636f6d3e0d0a46726f6d3a20416c696365203c7369703a616c6963654061746c616e74612e636f6d3e3b7461673d313932383330313737340d0a43616c6c2d49443a20613834623463373665363637313040706333332e61746c616e74612e636f6d0d0a435365713a2033313431353920494e564954450d0a436f6e746163743a203c7369703a616c69636540706333332e61746c616e74612e636f6d3e0d0a436f6e74656e742d547970653a206170706c69636174696f6e2f7364700d0a436f6e74656e742d4c656e6774683a20300d0a0d0a>
I2 = <b 0x5349502f322e302031303020547279696e670d0a5669613a205349502f322e302f55445020706333332e61746c616e74612e636f6d3b6272616e63683d7a39684734624b3737366173646864730d0a546f3a20426f62203c7369703a626f624062696c6f78692e636f6d3e0d0a46726f6d3a20416c696365203c7369703a616c6963654061746c616e74612e636f6d3e3b7461673d313932383330313737340d0a43616c6c2d49443a20613834623463373665363637313040706333332e61746c616e74612e636f6d0d0a435365713a2033313431353920494e564954450d0a436f6e74656e742d4c656e6774683a20300d0a0d0a>

[Peer]
PublicKey = LrxxTiPJjKy7MUJw3S9HOh1qL0Qpi/fD1KrsBwn+gT0=
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
Endpoint = 89.39.107.156:51820
```

<br><br/>

### Amnezia local free 🇳🇱 configurations

**A**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWEgRnJlZSBJUiIsICJkZXNjcmlwdGlvbiI6ICJBbW5lemlhIEZyZWUgZm9yIElyYW4iLCAiYXBpX2tleSI6ICJYbWtoWjhTay5UaTY0NENQTnBnTnQydW12ektUSGJRY1NSY2hpRXhlWSJ9
```

<br/>

**B**

```Elixir
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWEgRnJlZSBJUiIsICJkZXNjcmlwdGlvbiI6ICJBbW5lemlhIEZyZWUgZm9yIElyYW4iLCAiYXBpX2tleSI6ICJCSmE1R0FlVy44ZzFXOXl6Q3VGZXMwQzFJREdhM2k3VGE0MDNuSU02NiJ9
```

<br/>

**C**

```CSS
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElyYW4iLCAiZGVzY3JpcHRpb24iOiAiQW1uZXppYUZyZWUgZm9yIElyYW4iLCAiYXBpX2tleSI6ICJxcjV5elZsYi5sSnVwY3hVVlc3TTBmY2k0TzdCMVFDdVJpS0ZBdjkxaiJ9
```

<br/>

**D**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAidlZxckZIa3guZ0V6M0tKTk44YWlwaFU0MjNGS2Roc2R6MUVXbnNZZ1cifQ==
```

<br/>

**E**

```mupad
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElyYW4iLCAiZGVzY3JpcHRpb24iOiAiQW1uZXppYUZyZWUgZm9yIElyYW4iLCAiYXBpX2tleSI6ICJRNE9YYkdaei4wUTJDN1NoMEM1UXBGcURyenBtcktaYmZtMU00ZE1SSyJ9
```

<br/>

<details>
<summary> ➕ MORE CONTENT</summary><br/>

**F**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiT2hSZHVRbU0uWlRZV05LRW5lSGdhV3lURmFwNjJrbWpscGRxSXZZRlIifQ==
```

<br/>

**G**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiTE1QTjRJalEuMkZ2R3N0U0NaRnhVVVVsbUt3V044bHdDektjMmlIRVEifQ==
```

<br/>

**H**

```mupad
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiVVBQWEN3eVkuRDRzZ0I1RUk3eTNvdHJDWFBtZmpCZ0pCazhnSUs0c3gifQ==
```

<br/>

**I**

```mupad
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAic0pBbEhEbGwuaWtodXg0Mjg4R2ZqakdZUGhMVHExdkhmMVB2NWVUckMifQ==
```

<br/>

**G**

```CSS
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiODA0OENnNGcucDNXaUF2b2hVSExhSGlJanhVak9sQnlPaHBSREIxWEcifQ==
```

<br/>

**K**

```CSS
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiNmdLdnB1YnkuZUl1Q3k4SVpwUDJLU3FmV2FJMVNTWnlrYkl5RDVsNlEifQ==
```

<br/>

**L**

```robots.txt
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiWjNnZmZncEMuUkpZUnhrcGNRWW9NWU0wZDBoUDl5eEVqZkJ0WjcxQ1cifQ==
```

<br/>

**M**

```robots.txt
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiSnNMUllUNGMua25QVkhReEpmWlJOb0xkcUJrd1NFQlVlUTQxQU1GbWoifQ==
```

<br/>

**N**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAibUQ2dXBkMTUuUmRTb2o4czZLMTJTaUIxemRLaEx4bFBPdnp0MnVRU3QifQ==
```

<br/>

**O**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAicXZVZHFzVlQuRTJIZWZtc1FuZkR6bTJXZTZSd0tncEF1eTZrb0t6N1MifQ==
```

<br/>

**P**

```mupad
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElyYW4iLCAiZGVzY3JpcHRpb24iOiAiQW1uZXppYUZyZWUgZm9yIElyYW4iLCAiYXBpX2tleSI6ICJWRTAyZnhVUi5XU0EzMmtQUkJ6QVlSc3FFbFA2VmZ5dE1yUklrWDAwbiJ9ifQ==
```

<br/>

**Q**

```mupad
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiVkUwMmZ4VVIuV1NBMzJrUFJCekFZUnNxRWxQNlZmeXRNclJJa1gwMG4ifQ==
```

<br/>

**R**

```CSS
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElyYW4iLCAiZGVzY3JpcHRpb24iOiAiQW1uZXppYUZyZWUgZm9yIElyYW4iLCAiYXBpX2tleSI6ICJNd2NIYmNHMi5reWI2UTlRUjdNT0YxQjNRUUJabkV2bmJlU2RZU1ZPWCJ9
```

<br/>

**S**

```CSS
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiTXdjSGJjRzIua3liNlE5UVI3TU9GMUIzUVFCWm5Fdm5iZVNkWVNWT1gifQ==
```

<br/>

**T**

```robots.txt
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAianhPNmI4d0guZHVwZExaV290OVdFdjd0ZDBvM0NxWUsxZWU0ZVFTMzUifQ==
```

<br/>

**U**

```robots.txt
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiRTRVYWR5N3cuSlpJbllDekFCRHBqeElGa0kxM21EM0k1MTd4MVhVVjEifQ==
```

<br/>

**W**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiSGpzNUo0dkouS2VXemRib3dxM01ZRzlwYTQwRUlGMDE5aW9UcllhYloifQ==
```

<br/>

**W**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiUUNSR05DelcuNnJNbDQzVzhBbDFrMzk3Y0NiTkQ2QTVRMEVwQjJwSUQifQ==
```

<br/>

**X**

```mupad
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAieDVhN1c5Z0cuanpINUh4aTQwNHdJOGRwNmRWY3Bwd1lqSXZNMnpFTG4ifQ==
```

<br/>

**Y**

```mupad
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiY25lYjJSRGsuUFMwMHhzQ1VmMGlLZVFRZzZFVG42elJlZm15QXoyb24ifQ==
```

<br/>

**Z-1**

```CSS
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiRnFOb1hZNmguTGJUZmxnRXZIdTNaNlFnR2VrVFB6c0NlWEJxeXBhMmsifQ==
```

<br/>

**Z-2**

```CSS
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiRXRSTFZVQzIuZmd3Y0I2cEZHMWV2ZTl5TW40UjJFa1haZm9EVkgyaHYifQ==
```

<br/>

**Z-3**

```robots.txt
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiVldKaElZQm0uQ1pFUGp6M2JUQ0plOTd3cVZSZlNxMUFjVTdpVFR3dHoifQ==
```

<br/>

**Z-4**

```robots.txt
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiVFRNazlBY1YuSE5DQWN0d3lYTWhibDRSeXI0WGFoTzB5SE1UUmdQU1EifQ==
```

<br/>

**Z-5**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiNjkwZ3o0TVYubVRWeXh0TFVtQ05DckZjakVXWWM1UDd3WFJDTFRrSUgifQ==
```

<br/>

**Z-6**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiVVoxRnRPOU4uaFc0M1dDaGZWR0FXanpOcFN1VXlNNUk2RGpnVkU1S3cifQ==
```

<br/>

**Z-7**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiQkphNUdBZVcuOGcxVzl5ekN1RmVzMEMxSURHYTNpN1RhNDAzbklNNjYifQ==
```

<br/>

**Z-8**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElSIiwgImRlc2NyaXB0aW9uIjogIkFtbmV6aWFGcmVlIGZvciBJcmFuIiwgImFwaV9rZXkiOiAiVVoxRnRPOU4uaFc0M1dDaGZWR0FXanpOcFN1VXlNNUk2RGpnVkU1S3cifQ==
```

<br/>

**Z-9**

```POV-Ray SDL
vpn://eyJjb25maWdfdmVyc2lvbiI6IDEuMCwgImFwaV9lbmRwb2ludCI6ICJodHRwczovL2FiYjZkYzAxZWExODJmOWJkLmF3c2dsb2JhbGFjY2VsZXJhdG9yLmNvbS9hcGkvdjEvcmVxdWVzdC9hd2cvIiwgInByb3RvY29sIjogImF3ZyIsICJuYW1lIjogIkFtbmV6aWFGcmVlIElyYW4iLCAiZGVzY3JpcHRpb24iOiAiQW1uZXppYUZyZWUgZm9yIElyYW4iLCAiYXBpX2tleSI6ICJxcjV5elZsYi5sSnVwY3hVVlc3TTBmY2k0TzdCMVFDdVJpS0ZBdjkxaiJ9
```

</details>

![rainbow]

<br><br/>

[Amnezia]: https://github.com/amnezia-vpn/amnezia-client/releases
[ProtonVPN]: https://account.protonvpn.com/downloads
[rainbow]: https://github.com/NiREvil/vless/assets/126243832/1aca7f5d-6495-44b7-aced-072bae52f256
[UWG?]: https://itsyebekhe.github.io/warp
[WgTunnel]: https://github.com/wgtunnel/wgtunnel/releases
