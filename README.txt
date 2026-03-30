#############################################################################
#
# This file is part of the PR-Utils software suite.
# Copyright (C) 2018 by MIS lab (UPJV). All rights reserved.
#
# See https://home.mis.u-picardie.fr/~g-caron/fr/index.php?page=7 for more information.
#
# This software was developed at:
# MIS - UPJV
# 33 rue Saint-Leu
# 80039 AMIENS CEDEX
# France
#
# This file is provided AS IS with NO WARRANTY OF ANY KIND, INCLUDING THE
# WARRANTY OF DESIGN, MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.
#
# Description:
# Insight about how to set the project and build the program
#
# Authors:
# Guillaume Caron
#
#############################################################################

1. create a new directory named build in camera_effector_extrinsicCalibration_Staubli
2. use cmake to fill the build directory and locate ViSP (3.0.1 tested)
3. open the project in build or use make in the latter directory to build the exe file
4. run the program considering it looks for two files in the camera_effector_extrinsicCalibration_Staubli/data directory:
- cMo.txt: contains 4x4 matrices for the frame change from the object frame F_o to the camera frame F_c
- wMe_Staubli.txt : contains the X, Y, Z, rX, rY, rZ effector poses in the robot frame. X, Y, Z is the effector center position w_X in the robot frame and rX, rY, rZ are the Euler rotation angles applied to rotated the frame at w_X 
