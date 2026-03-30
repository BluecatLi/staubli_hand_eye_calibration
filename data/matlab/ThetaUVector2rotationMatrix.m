function [M] = ThetaUVector2rotationMatrix(tu)

minimum = 0.0001;

tu = reshape(tu, 3, 1);

theta = norm(tu(1:3));

if(abs(theta) < minimum)
    M = eye(3);
else
    tu(1:3) = tu(1:3) / theta;
    
    M = cos(theta)*eye(3)+sin(theta)*[0 -tu(3) tu(2) ; tu(3) 0 -tu(1) ; -tu(2) tu(1) 0]+(1-cos(theta))*(tu*tu');
end
