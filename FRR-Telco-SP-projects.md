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

## Ongoing projects/work/interest

As discussed on 2020-01-22, please list your ongoing projects, development & co. here.  Please link code / branches whenever possible!

## Tentative Roadmap

To be discuss during next meeting