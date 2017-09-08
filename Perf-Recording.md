Basic steps to get Perf Reports

1) Install Perf

2) Run `perf top` to get a generic overview of the system.  Screenshots of this are useful

3) Slightly more advanced usage:
> perf record -F 99 -g --call-graph=dwarf -- /usr/lib/frr/bgpd -A 127.0.0.1