function [t,y,rejected] = solve_adaptive(t0,te,y0,h,tol,f,df,method)
% Step doubling with absolute local tolerance; accept the finer result.
[~,~,~,p]=rk_coefficients(method);
t=t0; y=y0; rejected=0;
for attempt=1:100000
    if t(end)>=te, return; end
    h=min(h,te-t(end));
    if h<=eps(max(1,abs(t(end)))), error('Step too small'); end
    a=t(end); b=y(end);
    coarse=rk_step(a,b,h,f,df,method);
    half=rk_step(a,b,h/2,f,df,method);
    fine=rk_step(a+h/2,half,h/2,f,df,method);
    err=abs(fine-coarse)/(2^p-1);
    if err<=tol
        t(end+1,1)=a+h; y(end+1,1)=fine;
    else
        rejected=rejected+1;
    end
    factor=min(2,max(0.2,0.9*(tol/max(err,realmin))^(1/(p+1))));
    h=h*factor;
end
error('Maximum number of attempts exceeded');
end
