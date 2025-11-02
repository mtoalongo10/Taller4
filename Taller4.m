%% ************************************************************************
% ********- Respuesta al escalón e impulso del circuito RLC -**************
% ******************- Usando step e impulse -******************************
% *************************************************************************

% Parámetros del circuito
R = 100; % Resistencia (ohmios)
L = 0.1; % Inductancia (henrios)
Cap = 1e-6; % Capacitancia (faradios)
A = [0 1; -1/(L*Cap) -R/L]; % Matriz de Estado
B = [0; 1/L]; % Matriz de Entrada
C = [1/Cap 0]; % Matriz de Salida
D = 0; % Matriz de Transferencia directa

sys = ss(A,B,C,D);

figure;
subplot(2,1,1);
step(sys);
xlabel('Time [s]'); ylabel('Vc [V]');
subplot(2,1,2);
impulse(sys);
xlabel('Time [s]'); ylabel('Vc [V]');


%% ************************************************************************
% ************- Respuesta al escalón del circuito RLC -********************
% ***********************- Usando ode45 -**********************************
% *************************************************************************

ts = 0.015; % Tiempo de simulación
tspan = [0 ts];
u = 1; % Voltaje de entrada
x0 = [0; 0]; % Condiciones iniciales
[t, X] = ode45(@(t,x) modelRLC(t, x, A, B, u), tspan, x0);
y = C * X.' + D * u;

% Gráfica
figure;
plot(t, y, 'LineWidth', 1.3);
grid on
xlabel('Time [s]')
ylabel('Vc [V]')
title('Respuesta del sistema')
set(gca, 'FontSize', 11)


%% ************************************************************************
% ***********- Respuesta del sistema a una señal arbitraria -**************
% *************************- Usando ode45 -********************************
% *************************************************************************

A = [0 1; -1/(L*Cap) -R/L];
B = [0; 1/L];
C = [1/Cap 0];
D = 0;

% Parámetros de simulación
fs = 100000;              
tspan = 0:1/fs:0.05;      
N = length(tspan);  

% Señalde entrada
u = zeros(size(tspan));
u(tspan >= 0.015 & tspan < 0.03) = 5;  
u(tspan >= 0.03) = 10;                 

%Espacio de estados
X = zeros(N,2);  
t = zeros(1,N);

for k = 2:N
    [tk, Xk] = ode45(@(t,x) modelRLC(t, x, A, B, u(k-1)), [tspan(k-1), tspan(k)], X(k-1,:));   
    t(k) = tk(end);         %Ultimo elemento de tk
    X(k,:) = Xk(end,:);     %Ultimo Estado calculado
end

y = (C * X.' + D * u).';

% Gráfica
figure;
plot(t, y, 'LineWidth', 1.3);
grid on
xlabel('Time [s]')
ylabel('Vc [V]')
title('Respuesta del sistema')
set(gca, 'FontSize', 11)


%% ************************************************************************
% Aquí el código para definir el espacio de estados
function dx = modelRLC(t, x, A, B, u)
dx = A * x + B * u; % Ecuación de Estado
end
