#! /usr/bin/env python
"""
This is free software: you can redistribute it and/or modify it under the terms
of the GNU General Public License as published by the Free Software Foundation,
either version 3 of the License, or (at your option) any later version. It is
distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
PARTICULAR PURPOSE.  See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with
the code.  If not, see <http://www.gnu.org/licenses/>.

File name: 	helper_1.py
Created:	June 18th, 2020
Author:	Dr. Robert Lyon 

"""
from week_5.Task_01 import gravity
#  import gravity # Use this if compiling / testing from terminal


def main():
    """
    The entry point for program execution.

    :return: N/A
    """
    print("Helper file for Coursework 1.1 - do not modify me!")
    print("The tests below show the input and expected output.\r\r")

    print("Test 1.")
    m1 = 4960000000  # Mass of the U.S.S. Enterprise 1701-D
    m2 = 92000000  # Mass of Nimitz-Class Aircraft carrier.
    r = 100
    print("\tm1 = " + str(m1) + " kg (Mass of U.S.S. Enterprise 1701-D).")
    print("\tm2 = " + str(m2) + " kg (Mass of Nimitz-Class Aircraft carrier).")
    print("\tr = " + str(r) + " metres.")
    print("\tExpected Output = 3045 N")
    print("\tThat's about 70% of the world record human bite force (4337 N).")
    result = gravity.compute_attraction(m1, m2, r)
    print("\tActual Output = " + str(result))

    # Round result to 4 decimal places and compare
    if round(result, 4) != 3045.6166:
        print("\tFailed!")
    else:
        print("\tPassed!")


if __name__ == "__main__":
    # Executes the main method only if run as a script. Will not
    # execute main() if only parts of this file are imported in
    # to another file.
    main()
