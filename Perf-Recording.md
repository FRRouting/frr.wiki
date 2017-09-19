Basic steps to get Perf Reports

1) Install Perf (make sure perf version matches kernel version)
1) Install debug symbols for frr (for RHEL, frr-debuginfo)
1) Run `perf top -F 99 --call-graph=dwarf -p <pid>` to get a generic overview of the system.  Screenshots of this are useful
1) Slightly more advanced usage:
`perf record -F 99 -g --call-graph=dwarf -- /usr/lib/frr/bgpd -A 127.0.0.1`
then run `vtysh -b`, and wait for whatever event.  Kill -9 bgpd after you'd like to stop recording
1) run perf with -K to hide kernel symbols so we can focus on bgpd, ospfd, or zebra daemon.

Some related interesting tools/techniques can be found at:
http://gernotklingler.com/blog/gprof-valgrind-gperftools-evaluation-tools-application-level-cpu-profiling-linux/
and
http://www.thegeekstuff.com/2012/08/gprof-tutorial