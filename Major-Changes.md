This is a (incomplete) list of the major changes. Please update this wiki with changes you did or changes you are aware of and are missing here. Please only list major changes, not internal smaller modifications or bug fixes. The intent of this list is not a full changelog, but rather a small spec sheet of interesting changes.
Please list new RFCs as well.

## Quagga 1.1 → FRR 2.0
https://github.com/FRRouting/frr/wiki/Quagga-1.1-%E2%86%92-FRR-2.0


## FRR 2.0 → FRR 3.0
https://github.com/FRRouting/frr/wiki/FRR-2.0-%E2%86%92-FRR-3.0-Changelog


## FRR 3.0 → current master
   - ISIS-MT - https://tools.ietf.org/html/rfc5120
   - BGP - RPKI (RFC 6810)
   - BGP - v4 labeled unicast as per RFC 3107( https://datatracker.ietf.org/doc/draft-rosen-idr-rfc3107bis/ )  with partial implementation of https://datatracker.ietf.org/doc/draft-ietf-idr-bgp-prefix-sid/
   - BGP/Zebra - Type 2 and Type 3 EVPN routes with ability to do symmetric and asymmetric routing
       * RFC 6514 - BGP Encodings and Procedures for Multicast in MPLS/BGP IP VPN's
       * RFC 7432 - BGP MPLS-Based Ethernet VPN
       * draft-ietf-bess-evpn-overlay - A Network Virtualization Overlay Solution using EVPN
       * draft-ietf-bess-evpn-inter-subnet-forwarding - Integrated Routing and Bridging in EVPN
       * draft-ietf-bess-evpn-prefix-advertisement - IP Prefix Advertisement in EVPN
       * draft-ietf-idr-tunnel-encaps - The BGP Tunnel Encapsulation Attribute
       * draft-ietf-bess-evpn-proxy-arp-nd - Operational Aspects of Proxy-ARP/ND in EVPN Networks
   - EIGRP - https://tools.ietf.org/html/rfc7868
   - FRR - Tab completion for interface names, prefix-lists, route-maps and BGP peer names
   - BABEL - https://tools.ietf.org/html/rfc6126
   - PIM VRF - Added the ability to work with VRF's to PIM
   - OSPFv2 VRF - Added the ability to work with VRF's to OSPFv2
   - OSPFv2 Experimental SR - draft-ietf-ospf-segment-routing-extensions-24
   - ZEBRA - Add ability to create a static route that leaks across VRF's.  Additionally improve zapi to provide functionality for routing protocols to implement this.
