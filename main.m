clear; clc; close all;
methods={'Euler explicit','RK4','Euler implicit','Trapezoidal','Radau IIA','Gauss'};
% Smooth test: y'=-y, y(0)=1.
f=@(t,y) -y; df=@(t,y) -ones(size(y));
steps=2.^(-(2:7));
figure; hold on;
for m=1:numel(methods)
    errors=zeros(size(steps));
    for k=1:numel(steps)
        [t,y]=solve_fixed(0,1,1,steps(k),f,df,methods{m});
        errors(k)=max(abs(y-exp(-t)));
    end
    loglog(steps,errors,'o-','DisplayName',methods{m});
end
set(gca,'XScale','log','YScale','log'); grid on; legend('Location','best');
xlabel('Step size'); ylabel('Maximum absolute error'); title('Convergence on y''=-y');
% Stiff Prothero-Robinson test from coursework.
lambda=-1e6;
f=@(t,y) lambda*(y-sin(t))+cos(t); df=@(t,y) lambda*ones(size(y));
[t,y]=solve_fixed(0,7,0,0.01,f,df,'Radau IIA');
figure; subplot(2,1,1); plot(t,y,'-',t,sin(t),'--'); grid on;
legend('Radau IIA','Exact'); xlabel('t'); ylabel('y(t)');
subplot(2,1,2); semilogy(t,max(abs(y-sin(t)),eps)); grid on;
xlabel('t'); ylabel('Absolute error');
fprintf('Fixed Radau max error: %.4e\n',max(abs(y-sin(t))));
for tol=10.^(-8:-2)
    [ta,ya,rejected]=solve_adaptive(0,7,0,0.01,tol,f,df,'Radau IIA');
    fprintf('tol=%g accepted=%d rejected=%d max error=%.4e\n',tol,numel(ta)-1,rejected,max(abs(ya-sin(ta))));
end
