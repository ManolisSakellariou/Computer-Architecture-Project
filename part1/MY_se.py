#!/usr/bin/env python3
"""
my_se.py - gem5 Standard Library Configuration Script
EMulates an ARM system:
- MinorCPU
- PrivateL1 caches (L1I & L1D)
- L2 cache
- DDR3 μνήμη (SingleChannelDDR3_1600)
- Local binary με BinaryResource 
"""

import argparse
import sys

from gem5.isas import ISA
from gem5.components.processors.cpu_types import CPUTypes
from gem5.components.processors.simple_processor import SimpleProcessor
from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.memory import SingleChannelDDR3_1600
from gem5.components.cachehierarchies.classic.private_l1_private_l2_cache_hierarchy import (
    PrivateL1PrivateL2CacheHierarchy
)
from gem5.resources.resource import BinaryResource
from gem5.simulate.simulator import Simulator


def main():
	# 1. Use of argparse for inputs arguments
	parser = argparse.ArgumentParser(
		description="gem5 Standard Library ARM Simulation Script (Task 4a)"
	)
	
	# Path from the binary
	parser.add_argument(
		"--binary",
		type=str,
		required=True,
		help="Local path to ARM binary (./q3_binary)",
	)
	
	# Arguments for binary (N)
	parser.add_argument(
		"--binary-args",
		type=str,
		nargs="*",
		default=[],
		help="Arguments for binary (N)",
	)
	
	# CPU frequency
	parser.add_argument(
		"--cpu-freq",
		type=str,
		default="1GHz",
		help="Clock frequency"
	)
	# sizes
	parser.add_argument(
		"--l1i-size",
		type=str,
		default="16KiB",
		help="Size of L1 Instruction Cache",
	)
	parser.add_argument(
		"--l1d-size",
		type=str,
		default="16KiB",
		help="Size of L1 Data Cache",
	)
	parser.add_argument(
		"--l2-size",
		type=str,
		default="256KiB",
		help="Size of L2 Cache",
	)
	
	args = parser.parse_args()
	
	
	
	processor =  SimpleProcessor(
	CPUTypes.MINOR, num_cores=1, isa=ISA.ARM, clk_freq="2.8GHz"
	)
	
	memory = SingleChannelDDR3_1600(size="1GiB")
	
	cache_hierarchy = PrivateL1PrivateL2CacheHierarchy(
		l1d_size=args.l1d_size,
		l1i_size=args.l1i_size,
		l2_size=args.l2_size
	)
	
	board = SimpleBoard(
		clk_freq=args.cpu_freq,
		processor=processor,
		memory=memory,
		cache_hierarchy=cache_hierarchy
	)
		
	binary_resource = BinaryResource(local_path=args.binary)
	board.set_se_binary_workload(
		binary=binary_resource,
		arguments=args.binary_args
	)
	
	simulator = Simulator(board=board)
	
	simulator.run()
	
if __name__ == "__m5_main__":
		main()