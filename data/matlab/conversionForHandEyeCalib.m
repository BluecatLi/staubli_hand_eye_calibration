% X, Y, Z: mm
% RX, RY, RZ: rotation vector °
% To test, set UR_robot_poses = [-114.58, -625.3, 312.54, 169.21, 58.64, 0.59]; 
% you should obtain -114.5800 -625.3000  312.5400 -179.0107    0.0567  -38.2282

UR_robot_poses = ...
    [371.47, -512.98, 228.05, 23.54, 117.16, 9.95 ;
    307.95, -452.25, 85.9, 13.82, 103.51, -0.89 ;
    245.61, -446.43, 4.1, 16.59, 97.73, -11.21 ;
    440.88, -300.87, 7.36, 19.8, 96.58, -24.91 ;
    438.77, -239.04, 105.52, 22.28, 110.06, -37.78 ;
    565.03, -106.47, 237.51, 50.32, 113.64, -41.21];

% deg to rad
UR_robot_poses(:,4:6) = UR_robot_poses(:,4:6) * pi / 180.0;
    
%axis angle to Euler angles
for i=1:size(UR_robot_poses,1)
    %angles(i,1) = norm(UR_robot_poses(:,4:6));
    %UR_robot_poses(i,4:6) = UR_robot_poses(i,4:6) / angles(i);
    %UR_robot_poses(i,4:6) = rotm2eul(axang2rotm([UR_robot_poses(i,4:6), angles(i)]), 'XYZ');
    [phi, theta, psi] = rotationMatrix2RzyxVector(ThetaUVector2rotationMatrix(UR_robot_poses(i,4:6)));
    UR_robot_poses(i,4:6) = [psi, theta, phi];
end

% rad to deg
UR_robot_poses(:,4:6) = -UR_robot_poses(:,4:6) * 180.0 / pi;

UR_robot_poses
