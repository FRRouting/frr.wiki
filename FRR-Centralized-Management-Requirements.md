1. Running DB and Candidate DB should be part of centralized management. 
1. Functions like validation and rollback should be part of centralized management.
1. Each process should be stateless w.r.t configuration. 
   > An IPC landing at process should trigger proper callback function to apply configuration.
1. Each process should have single IPC to centralized management. 
1. Centralized management should have multiple plugins to rest of the interface (CLI, RESTCONF, NETCONF). 
1. Support for open config yang or IETF config.
   > There are two ways we can support open config yangs.
   > > Maintain two yang data models.

   > > Support conversion of OC yang to FRR native yang. (performance issues and complex)
1. Feedback of any backend issues during apply stage needs to be passed to centralized management. 
1. State and operational support.
1. Replay of configuration after process restarts.

