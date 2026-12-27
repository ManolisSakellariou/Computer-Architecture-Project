# Computer-Architecture-Project
This is a project for my Advanced Computer Architecture class.
## Μέρος Πρώτο
### Ερώτημα 1
Βασικά χαρακτηριστικά του συστήματος του αρχείου starter_se.y:
- Atomic CPU with no L1,L2 caches
- Clock Frequency: 4Ghz
- Number of Cores: 1
- Memory: 2 Gbs of DDR3_1600_8X8 with 2 memory channels and no memory ranks
### Ερώτημα 2
We can aslo confirm these characteristics with config.ini config.json. In the system.cou_cluster.clk_domain: clock=250. This indicates a clock period of 250ps and a clock frequency of 4Ghz. In system: mem_ranges=0:2147483648 indicates 2 Gbs of memory.
