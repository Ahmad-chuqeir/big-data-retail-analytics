function [A,b,c,p] = rk_coefficients(method)
% Butcher coefficients and classical order.
switch method
    case 'Euler explicit'
        A=0; b=1; p=1;
    case 'RK4'
        A=[0 0 0 0; 1/2 0 0 0; 0 1/2 0 0; 0 0 1 0];
        b=[1;2;2;1]/6; p=4;
    case 'Euler implicit'
        A=1; b=1; p=1;
    case 'Trapezoidal'
        A=[0 0;1/2 1/2]; b=[1;1]/2; p=2;
    case 'Radau IIA'
        A=[5/12 -1/12;3/4 1/4]; b=[3;1]/4; p=3;
    case 'Gauss'
        A=[1/4 1/4-sqrt(3)/6;1/4+sqrt(3)/6 1/4];
        b=[1;1]/2; p=4;
    otherwise
        error('Unknown method');
end
c=sum(A,2);
end
