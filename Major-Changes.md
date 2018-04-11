This is a (incomplete) list of the major changes. Please update this wiki with changes you did or changes you are aware of and are missing here. Please only list major changes, not internal smaller modifications or bug fixes. The intent of this list is not a full changelog, but rather a small spec sheet of interesting changes.
Please list new RFCs as well.

## Quagga 1.1 → FRR 2.0
https://github.com/FRRouting/frr/wiki/Quagga-1.1-%E2%86%92-FRR-2.0


## FRR 2.0 → FRR 3.0
https://github.com/FRRouting/frr/wiki/FRR-2.0-%E2%86%92-FRR-3.0-Changelog

## FRR 3.0 → FRR 4.0
https://github.com/FRRouting/frr/wiki/Frr-3.0-%E2%86%92-4.0

## FRR 4.0 → current master
* PIM: Add a Multicast Trace Command [draft-ietf-idmr-traceroute-ipm-05](https://tools.ietf.org/html/draft-ietf-idmr-traceroute-ipm-05)
* IS-IS: Implement Three-Way Handshake as per [RFC5303](https://tools.ietf.org/html/rfc5303)
* BGPD: Implement VPN-VRF route leaking per [RFC4364](https://tools.ietf.org/html/rfc4364). Please see the `BGP VRFs` section in the BGP section of the online manual.
* BGPD : Implement VRF with NETNS backend
* PBRD: Add a new Policy Based Routing Daemon.  Allow users to create and specify policy maps for controlling routing.