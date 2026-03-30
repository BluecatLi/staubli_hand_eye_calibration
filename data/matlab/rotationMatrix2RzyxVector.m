function [phi, theta, psi] = rotationMatrix2RzyxVector(R)
% phi: Rz done first

nx = R(1,1);
ny = R(2,1);

phi = atan2(ny,nx) ;
si = sin(phi) ;
co = cos(phi) ;

nz = R(3,1);

theta = atan2(-nz, co*nx+si*ny) ;

ax = R(1,3);
ay = R(2,3);
ox = R(1,2);
oy = R(2,2);

psi = atan2(si*ax-co*ay,-si*ox+co*oy);
