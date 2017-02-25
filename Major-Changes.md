This is a (incomplete) list of the major changes. Please update this wiki with changes you did or changes you are aware of and are missing here. Please only list major changes, not internal smaller modifications or bug fixes. The intent of this list is not a full changelog, but rather a small spec sheet of interesting changes.
Please list new RFCs as well.

## Quagga 1.1 -> FRR 2.0
- JSON Support
- BGP
  - Performance and Scale Fixes
  - AddPath Support
  - Remote-AS internal/external Support
  - BGP Hostname https://tools.ietf.org/id/draft-walton-bgp-hostname-capability-02.html
  - Update Groups
- Unnumbered Support (Zebra, BGP and OSPF)
   https://tools.ietf.org/html/rfc5549
- Nexthop Tracking (Zebra and BGP)
- VRF Lite (Linux VRF device support, Zebra and BGP)
- Snapcraft Packaging. FRR includes the snapcraft files for creating Snap packages. For more details on Snap 
  packages, see https://snapcraft.io/
- Unit test Infrastructure (`make check`) changed to pytest (from previously DejaGNU)
- Several fixes for OpenBSD (ospfd and ospf6d now work)
- zebra
 - MPLS support - static LSPs (IPv4 and IPv6)
- ldpd daemon ported from OpenBSD
 - RFC 5036 - LDP Specification
 - RFC 4447 - Pseudowire Setup and Maintenance Using the Label Distribution Protocol (LDP)
 - RFC 4762 - Virtual Private LAN Service (VPLS) Using Label Distribution Protocol (LDP) Signaling
 - RFC 6720 - The Generalized TTL Security Mechanism (GTSM) for the Label Distribution Protocol (LDP)
 - RFC 7552 - Updates to LDP for IPv6
- ripd and ripngd
 - Several minor fixes (16 ANVL tests went from failing to passing)
- zebra,bgpd,ripd,ripngd,ospfd,ospf6d
 - support 32-bit route-tags in the case of zebra,ospf,ospf6d,bgp and 16-bit route-tags in the case of ripd,ripngd


## FRR 2.0 -> Current Master
- bgp
 - https://tools.ietf.org/html/rfc8092 (Large Community Support)
- ldp
 - Support for unnumbered interfaces
 - RFC 5561 - LDP Capabilities
 - RFC 5918 - LDP 'Typed Wildcard' Forward Equivalence Class (FEC)
 - RFC 5919 - Signaling LDP Label Advertisement Completion
 - RFC 6667 - LDP 'Typed Wildcard' Forwarding Equivalence Class (FEC) for PWid and Generalized PWid FEC Elements
 - RFC 7473 - Controlling State Advertisements of Non-negotiated LDP Applications
- ospf v3
 - RFC 4552 - Authentication/Confidentiality for OSPFv3
- isis
 - https://datatracker.ietf.org/doc/draft-ietf-rtgwg-backoff-algo/
- pim
 - Support for unnumbered interfaces
 - https://tools.ietf.org/html/rfc4611 (MSDP Support)
 - https://tools.ietf.org/html/rfc4601 (More SM Support)