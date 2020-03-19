# FRR Telco/SP projects

This page aims to collect on-going projects related to Telco and Service Provider. The goal is to exchange about missing features in FRR and attempt to organize work to develop these features.

Meeting: by-weekly Wednesday from 16h00 to 17h00 (GMT+1) starting from the 22nd of January 2020.

## Minutes

* Pad from 2020-01-22 call: https://pads.ccc.de/frr-20200122
* Pad from 2020-02-05 call https://pads.ccc.de/SirC0aOh6x

### 2020-02-19 call

Brief status about on-going development for IS-IS Segment Routing was provided by Olivier. Due to its contribution to OpenDaylight, Olivier will provide PR next week.

BGP-LS interest was requested. For the moment, some peoples are interested by the feature, but have no plan to develop part of BGP-LS code. Olivier will re-contact people that are interested by developing such function and will share the old code that has been developed 3 years ago (on Quagga base prior to FRR project). Unfortunately, it is not possible to merge this code as is in the current FRR master. So, only new files (parser and serializer) will be publish.

A point was done about the Traffic Engineering Database. This feature is mandatory for BGP-LS but will be of interest for other part e.g. RSVP-TE, PCE. Olivier clarified how he saw the use of Traffic Engineering Database. In one side, there are daemons (IS-IS or OSPF) which are in charge to fulfil it from the TE information they receive from neighbours and what is configured on the interfaces. And in other side, daemon consumers which will have access to the TED either via ZEBRA and new ZAPI messages (e.g. BGP for BGP-LS) or directly (e.g. IS-IS for Segment Routing flexible algorithm) since the TED will be stored in the same address space as the process that will produce it e.g. IS-IS.

Olivier suggested establishing a roadmap for future developments. It may still be too early. However, it was decided to review the list of requested features listed in the FRR Wiki. Renato suggested seeing this during the weekly FRR meetings. Olivier will ask Donald to add this to the agenda of the next FRR meetings.

### 2020-03-05 call

The call was mostly devoted to discuss the Pull Request [#5865](https://github.com/FRRouting/frr/pull/5865) about providing support to SRv6. The proposed modification has huge impact to zebra layer. Indeed, Segment Routing with IPv6 data plane is complex as it introduces a new mechanism to forward packet. In addition, if RFC 8754 which defined IPv6 SR Header has been published, there is many discussion at IETF about the SRv6 Network Programming draft https://datatracker.ietf.org/doc/draft-ietf-spring-srv6-network-programming/ (see SPRING mail archive) which the PR aims to implement. It was decided to ask the author of the PR about the roadmap and objectives of this PR to have a better understanding.

### 2020-03-18 call

Four subject were discuss during this call:
* Author of Zebra SRv6 finally answer telling that he is busy right now and back to the PR next month. So, the FRR community will wait until there is more information provided
* A new Pull Request (https://github.com/danos/vyatta-protocols-frr/pull/3) to integrate IS-IS in DANOS project, which embed FRR for the routing protocol stack, was discussed. Indeed, DANOS (formely vyatta) uses yang model to structure its CLI and ease translation to vtshy commands to FRR. Unfortunately, the PR ignore the FRR yang models and produce a new one which is different from the FRR IS-IS yang model, but described the same data model. It seems hard to converge between both project, first because DANOS used an old FRR release (version 6.0), and because they already have yang models (in particular for the interface) that are augment by the IS-IS yang model. Convergence will take time and FRR community decided to follow from distance DANOS while suggesting that they use the latest version of FRR. Alistaire offer to contact DANOS peoples.
* Olivier present its ideas about conveying Traffic Engineering information from routing daemon (OSPF / IS-IS) to BGP for BGP-LS and ask if ZEBRA should just play a broker role or could store a cache of these TE information. The objectives is to ease the initial transmission of the TE info from the routing daemon to BGP. In the first case, this impose a new synchronisation exchange while the second is closer to the actual ZAPI interface (i.e. the same behaviour used to redistribute route). Donald raise the point that ZEBRA must not be overloaded and suggest to go to the new pthread architecture for ZEBRA communication. Olivier will have a look to this new mechanism and will refine the TE code in order to have a better idea of volume and number of exchange between routing protocol and BGP this will represent.
* Finally, Segment Routing stuff was discuss. Olivier is working from home due to containment in France. So, he has not yet finish SR patch and a new request to support ECMP for OSPF take also its attention. First PR for IS-IS and OSPF will be proposed for next week

## Ongoing projects/work/interest

As discussed on 2020-01-22, please list your ongoing projects, development & co. here.  Please link code / branches whenever possible!

## Tentative Roadmap

To be discuss during next meeting