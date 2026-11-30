function [t,y] = solve_fixed(t0,te,y0,h,f,df,method)
% Fixed step; adjust the grid to end exactly at te.
n=ceil((te-t0)/h); t=linspace(t0,te,n+1)'; y=zeros(size(t)); y(1)=y0;
for k=1:n
    y(k+1)=rk_step(t(k),y(k),t(k+1)-t(k),f,df,method);
end
end
