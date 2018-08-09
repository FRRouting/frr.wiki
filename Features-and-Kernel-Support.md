|Feature| Linux Version| NetBSD | FreeBSD | OpenBSD | Solaris |
|:---:|:---:|:---:|:---:|:---:|:---:|
|VRF/L3VPN | 4.8(A) | - | - | - | - |
|EVPN | 4.17 | CP | CP | CP | CP |
|PIM | 4.18 | SSM | SSM | - | SSM |
|MPLS | 4.5 | - | - | Yes | - |
|LDP | 4.5 | CP | CP | Yes | CP |
|VPLS | CP | CP | CP | Yes | CP |
|OSPF-SR | 4.12(C) | CP | CP | CP | CP |
|PBR | Yes(B) | - | - | - | - |
|BGP FlowSpec | CP | CP | CP | CP | CP |


##### (A) = Earlier versions have limited support and may work to some degree.
##### (B) = Depends on `ip rules` which is pretty much available on any recent linux kernel.
##### (C) = Earlier versions (starting from 4.5) limit the maximum label depth to two, which is too restricting for Segment Routing.
##### CP = Control Plane only, We can take data received and pass it on, there is no DataPlane installation at this point.
