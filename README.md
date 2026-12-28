# Computer-Architecture-Project
This is a project for my Advanced Computer Architecture class.
The parameters in this project that are gonna be used are: N=22765, B=0, F=2.75Ghz, AEM=11345
## Part One
### Section One
#### Question 1.1
Basic system characteristics of the starter_se.py file:
- CPU is specified as "minor" in the command line. It has private L1 caches and a shared L2  cache. If the type was "atomic" no caches would have been used.
- Clock Frequency: 4Ghz
- Operating Voltage: 1.2V
- Number of Cores: 1
- Memory: 2 GiBs of DDR3_1600_8X8 with 2 memory channels and no memory ranks
### Section Two
#### Question 1.2.a
We can aslo confirm these features with config.ini and config.json.  In the system.cpu_cluster.cpus section we can observe type=BaseMinorCPU, indicating "minor" CPU type. In the system.cpu_cluster.clk_domain: clock=250. This indicates a clock period of 250ps and a clock frequency of 4Ghz. In the system section: mem_ranges=0:2147483648 indicates 2 GiBs of memory, memories=system.mem_ctrls0.dram system.mem_ctrls1.dram indicates 2 dram channels. In the system.cpu_cluster.voltage_domain section: voltage=1.2 indicates that 1.2V is the operating voltage. Lastly, there is only one cpu core and no additional cores are mentioned explicitly.
#### Question 1.2.b
Term explanation: simSeconds is the total simulation time [^1]. simInsts is the number of instructions executed by the CPU [^1]. simTicks is the total number of ticks of the simulation (the default is 1 tick equals 1 ps) [^1] [^2]. hostInstRate is a metric of the CPU calculated as the simulated instructions per second.
#### Question 1.2.c 
We can find in stats.txt the total committed instructions in the section system.cpu_cluster.cpus.commitStats0.numInsts = 5020. Also, we can observe that simInsts = 5020 and simOps = 5185. The simulated instructions are the same number as the commited ones. Furthermore, there are more simulated operations than instructions, as the instructions are broken up into multiple micro operations and there are instructions that support multiple operations (SIMD).
#### Question 1.2.d
The file stast.txt also provides us information about the caches. Specifically the overall L1 accesses are system.cpu_cluster.cpus.dcacheoverallAccesses::total = 2161 (data cache) and system.cpu_cluster.cpus.icache.overallAccesses::total = 2744 (instruction cache). The overall L2 accesses are system.cpu_clusterl2.overallAccesses::total = 479.
We could also calculate the L1 through Average Memory Access Time, AMATl1 = HitTimeL1 + MissRateL1xMissPenaltyL1. Where MissPenaltyL1 = AMATl2 and AMATl2 = HitTimel2 + MissRateL2xMissPenaltyL2 (the result would be in cycles).

### Section Three
In this section we are gonna run our programmes using the gem5 CPU models. Particularly gem5 has three in-order CPU models:

**AtomicSimpleCPU**

#### Question 1.3.a
In this question we will compile a simple C programme, that adds linearly the numbers from 1 to N. Using se.py we will run it using a MinorCPU and TimingSimpleCPU in an AARCH64 architecture.
Using the MinorCPU model the programme executed in 135551500 simTicks or 0.000136 simSeconds and with a hostInstRate of 184064 inst/s.
Using the TimingSimpleCPU model the programme executed in 184063000 simTicks or 0.000184 simSeconds and with a hostInstRate of 733602 inst/s.
#### Question 1.3.b
Result explanation.
#### Question 1.3.c
In this question we simulated the 2 CPU models using clock frequency = 2.5GHz and a DDR5_6400_4X8 for main memory.
Using the MinorCPU model the programme executed in 146731600 simTicks or 0.000147 simSeconds(0.147ms) and with a hostInstRate of 240191  inst/s.
Using the TimingSimpleCPU model the programme executed in 85626000 simTicks or 0.000186 simSeconds(0.186ms) and with a hostInstRate of 594602 inst/s.

[^1]:[Understanding gem5 statistics and output](https://www.gem5.org/documentation/learning_gem5/part1/gem5_stats/)
[^2]:[Adding parameters to SimObjects and more events](https://www.gem5.org/documentation/learning_gem5/part2/parameters/)
[^3]:[SimpleCPU](https://www.gem5.org/documentation/general_docs/cpu_models/SimpleCPU)
