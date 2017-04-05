This is a (incomplete) list of the major changes. Please update this wiki with changes you did or changes you are aware of and are missing here. Please only list major changes, not internal smaller modifications or bug fixes. The intent of this list is not a full changelog, but rather a small spec sheet of interesting changes.
Please list new RFCs as well.

## Quagga 1.1 → FRR 2.0
- **bgpd**
    - Performance and Scale Fixes
    - AddPath Support
    - Remote-AS internal/external Support
    - [BGP Hostname support](https://tools.ietf.org/id/draft-walton-bgp-hostname-capability-02.html)
    - Update Groups
    - [RFC 5549 - Unnumbered support](https://tools.ietf.org/html/rfc5549)
    - Nexthop Tracking
    - Support for 32-bit route-tags
- **zebra**
    - MPLS support - static LSPs (IPv4 and IPv6)
    - Support for 32-bit route-tags
    - [RFC 5549 - Unnumbered support](https://tools.ietf.org/html/rfc5549)
    - Nexthop Tracking
- **ospfd**
    - OpenBSD support restored
    - Support for 32-bit route-tags
    - [RFC 5549 - Unnumbered support](https://tools.ietf.org/html/rfc5549)
- **ospf6d**
    - OpenBSD support restored
    - Support for 32-bit route-tags
- **ldpd**
    - Daemon ported from OpenBSD
    - [RFC 5036 - LDP Specification](https://tools.ietf.org/html/rfc5036)
    - [RFC 4447 - Pseudowire Setup and Maintenance Using the Label Distribution Protocol (LDP)](https://tools.ietf.org/html/rfc4447)
    - [RFC 4762 - Virtual Private LAN Service (VPLS) Using Label Distribution Protocol (LDP) Signaling](https://tools.ietf.org/html/rfc4762)
    - [RFC 6720 - The Generalized TTL Security Mechanism (GTSM) for the Label Distribution Protocol (LDP)](https://tools.ietf.org/html/rfc6720)
    - [RFC 7552 - Updates to LDP for IPv6](https://tools.ietf.org/html/rfc7552)
- **ripd**, **ripngd**
    - Several minor fixes (16 ANVL tests went from failing to passing)
    - Support for 16-bit route-tags
- VRF Lite (Linux VRF device support, Zebra and BGP)
  [Instructions](https://www.kernel.org/doc/Documentation/networking/vrf.txt)
- Snapcraft Packaging. FRR includes the snapcraft files for creating Snap packages. For more details on Snap 
  packages, see https://snapcraft.io/
- Unit test Infrastructure (`make check`) changed to pytest (from previously DejaGNU)
- JSON Support


## FRR 2.0 → FRR 3.0
- **bgpd**
    - [BGP Shutdown Message](https://tools.ietf.org/html/draft-ietf-idr-shutdown-06)
    - [RFC 8092 - Large Communities Attribute](https://tools.ietf.org/html/rfc8092)
    - [RFC 7432 - Partial support with Ethernet VPN]( http://tools.ietf.org/html/rfc7432)
    - [EVPN RT-5 - Partial support with EVPN RT-5]( https://tools.ietf.org/html/draft-ietf-bess-evpn-prefix-advertisement-04)
    - [IDR Tunnel - Support for VXLAN ext. community ( router mac https://tools.ietf.org/html/draft-ietf-idr-tunnel-encaps-03#section-3.2.1)
    - misc fixes related to IPv6 VPN feature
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
    - [SPF Backoff](https://datatracker.ietf.org/doc/draft-ietf-rtgwg-backoff-algo/)
- **pimd**
    - Support for unnumbered interfaces
    - [RFC 4611 - Multicast Source Discovery Protocol (MSDP) Deployment Scenarios](https://tools.ietf.org/html/rfc4611)
    - [RFC 4601 - Protocol Independent Multicast - Sparse Mode](https://tools.ietf.org/html/rfc4601)
- **nhrpd**
    - new daemon
    - [RFC 2332 - NBMA Next Hop Resolution Protocol (NHRP)](https://tools.ietf.org/html/rfc2332)
    - only works on Linux, for NBMA-GRE tunnels. No ATM support. Not supported on BSD systems.
- **watchfrr**
    - `-m` and `-M` options have been changed to long options
- **CLI**
    - Parser rewritten in Bison
    - Lexer rewritten in Flex
    - Definition grammar overhauled
- **Label Manager**
    - New Label Manager to share MPLS Label Space between different daemons.

## FRR 3.0 → current master