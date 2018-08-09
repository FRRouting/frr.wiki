|Feature| Linux Version| NetBSD | FreeBSD | OpenBSD | Solaris |
|:---:|:---:|:---:|:---:|:---:|:---:|
|VRF | 4.8 1 | - | - | - | - |
|EVPN | 4.17 | CP | CP | CP | CP |
|PIM | 4.18 | SSM | SSM | SSM | SSM |
|MPLS | 4.5 |  - | - | Yes | - |
|PBR | Yes 2 | - | - | - | - |
|BGP FlowSpec | CP | CP | CP | CP | CP |

1 = Earlier versions have limited support and may work to some degree.
2 = Depends on `ip rules` which is pretty much available on any recent linux kernel
CP = Control Plane only, We can take data received and pass it on, there is no DataPlane installation at this point.
