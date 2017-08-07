Protocols & Features
---------------------
- **bgpd**
    - [BGP Shutdown Message](https://tools.ietf.org/html/draft-ietf-idr-shutdown-06)
    - [RFC 8092 - Large Communities Attribute](https://tools.ietf.org/html/rfc8092)
    - [RFC 7432 - Partial support with Ethernet VPN]( http://tools.ietf.org/html/rfc7432)
    - [EVPN RT-5 - Partial support with EVPN RT-5]( https://tools.ietf.org/html/draft-ietf-bess-evpn-prefix-advertisement-04)
    - [IDR Tunnel - Support for VXLAN ext. community ( router mac https://tools.ietf.org/html/draft-ietf-idr-tunnel-encaps-03#section-3.2.1)
    - miscellaneous fixes related to the IPv6 VPN feature
    - support for IPv4/IPv6 VPN Graceful Restart
- **ldpd**
    - Support for unnumbered interfaces
    - [RFC 5561 - LDP Capabilities](https://tools.ietf.org/html/rfc5561)
    - [RFC 5918 - LDP 'Typed Wildcard' Forward Equivalence Class (FEC)](https://tools.ietf.org/html/rfc5918)
    - [RFC 5919 - Signaling LDP Label Advertisement Completion](https://tools.ietf.org/html/rfc5919)
    - [RFC 6667 - LDP 'Typed Wildcard' Forwarding Equivalence Class (FEC) for PWid and Generalized PWid FEC Elements](https://tools.ietf.org/html/rfc6667)
    - [RFC 7473 - Controlling State Advertisements of Non-negotiated LDP Applications](https://tools.ietf.org/html/rfc7473)
- **ospfd**
    - [RFC 4552 - Authentication/Confidentiality for OSPFv3](https://tools.ietf.org/html/rfc4552)
- **isisd**
    - [Draft - SPF Backoff](https://datatracker.ietf.org/doc/draft-ietf-rtgwg-backoff-algo/)
- **pimd**
    - Support for unnumbered interfaces
    - [RFC 4611 - Multicast Source Discovery Protocol (MSDP) Deployment Scenarios](https://tools.ietf.org/html/rfc4611)
    - [RFC 4601 - Protocol Independent Multicast - Sparse Mode](https://tools.ietf.org/html/rfc4601)
- **nhrpd**
    - Added daemon
    - [RFC 2332 - NBMA Next Hop Resolution Protocol (NHRP)](https://tools.ietf.org/html/rfc2332)
    - Only works on Linux, for NBMA-GRE tunnels. No ATM support. Not supported on BSD systems.

Bugfixes
---------
* Too many to count

Miscellaneous
-------------
- **watchfrr**
    - `-m` and `-M` options have been changed to long options

Internal
--------
- **CLI**
    - Parser rewritten in Bison
    - Lexer rewritten in Flex
    - Definition grammar overhauled
- **Label Manager**
    - New Label Manager to share MPLS Label Space between different daemons.
- **Style**
    - Codebase has been reformatted to match kernel style

CLI
----
_Deprecated:_

| CLI                                | Use Instead                   |
|------------------------------------|-------------------------------|
| `[no] timers lsa arrival (0-1000)` | `[no] timers lsa min-arrival` |
|                                    |                               |

Known Bugs
----------
[--]