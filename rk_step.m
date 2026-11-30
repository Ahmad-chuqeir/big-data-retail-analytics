function yn = rk_step(t,y,h,f,df,method)
% One Runge-Kutta step for a scalar ODE; Newton for implicit stages.
[A,b,c,~]=rk_coefficients(method);
s=numel(b); tt=t+h*c; Y=y*ones(s,1);
if all(all(triu(A)==0))
    for i=1:s
        if i>1, Y(i)=y+h*A(i,1:i-1)*f(tt(1:i-1),Y(1:i-1)); end
    end
else
    for iter=1:20
        F=Y-y-h*A*f(tt,Y);
        J=eye(s)-h*A*diag(df(tt,Y));
        delta=J\F;
        Y=Y-delta;
        if norm(delta,inf)<=1e-12*(1+norm(Y,inf)), break; end
    end
    if iter==20 && norm(delta,inf)>1e-12*(1+norm(Y,inf))
        error('Stage Newton iteration did not converge');
    end
end
% Stiffly accurate schemes: last stage equals the next solution.
if norm(A(end,:)'-b,inf)<1e-14 && abs(c(end)-1)<1e-14
    yn=Y(end);
else
    yn=y+h*b'*f(tt,Y);
end
end
