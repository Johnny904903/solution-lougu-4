# AT_arc012_4 [ARC012D] Don't worry. Be Together

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc012_4

## 题目描述

有 $N$ 个人站在二维平面上的格点上。  
每一回合，每个人都必须向上、下、左、右四个方向中的某一个方向恰好移动 $1$ 单位。  
重复进行这个操作，要求在第 $T$ 回合结束时，所有人都能同时到达原点 $(0,0)$。  
请输出所有人各自的移动方式的组合数对 $modulo$ 取余的结果。  
如果无论如何都无法让所有人同时到达原点，则输出 $0$。  
输入按以下格式从标准输入读入。

> $N$ $T$ $modulo$ $x_1$ $y_1$ $x_2$ $y_2$ : : $x_N$ $y_N$

- 第 $1$ 行输入三个整数，分别表示人数 $N(1\leq N\leq 100,000)$，移动回合数 $T(1\leq T\leq 100,000)$，正整数 $modulo$，以空格分隔。
- 第 $2$ 行到第 $N+1$ 行的第 $i+1$ 行，输入第 $i$ 个人的坐标 $x_i,\ y_i$，以空格分隔。

测试数据包含以下三种数据集之一，每个数据集中的 $modulo,\ x_i,\ y_i$ 的取值范围不同。  
如果你能对某一数据集中的所有测试数据输出正确答案，即使在其他数据集上输出错误，也会获得部分分数。  
- part1（$40$ 分）：$modulo=1,000,000,007$，$-1,000,000\leq x_i,\ y_i\leq 1,000,000$
- part2（$30$ 分）：$1\leq modulo\leq 1,000,000,007$，$-100\leq x_i,\ y_i\leq 100$
- part3（$30$ 分）：$1\leq modulo\leq 1,000,000,007$，$-1,000,000\leq x_i,\ y_i\leq 1,000,000$

请输出恰好在 $T$ 回合后所有人都能到达原点的移动方式组合数对 $modulo$ 取余的结果。  
如果无论如何都无法让所有人同时到达原点，则输出 $0$。  
输出请在标准输出中给出，末尾需换行。

```
2 2 1000000007
1 1
-1 -1
```

```
4
```

- $x$ 坐标正方向为右，$y$ 坐标正方向为上。
- 在第 $2$ 回合，两个人到达原点的方法有以下 $4$ 种。
- 第 $1$ 个人依次向下、右移动，第 $2$ 个人依次向上、左移动。
- 第 $1$ 个人依次向下、右移动，第 $2$ 个人依次向左、上移动。
- 第 $1$ 个人依次向右、下移动，第 $2$ 个人依次向上、左移动。
- 第 $1$ 个人依次向右、下移动，第 $2$ 个人依次向左、上移动。

```
4 4 1000000007
0 4
4 0
-4 0
0 -4
```

```
1
```

- 每个人只能直线走向原点，没有其他方案，所以答案为 $1$。

```
1 6 10
0 0
```

```
0
```

- $6$ 回合内从原点回到原点的方法有 $400$ 种，$400$ 对 $10$ 取余为 $0$，所以输出 $0$。

```
3 7 12345
2 3
0 1
-2 -1
```

```
11415
```

## 输入格式

第 $1$ 行输入三个整数 $N$、$T$、$modulo$，以空格分隔。  
接下来 $N$ 行，每行输入两个整数 $x_i$、$y_i$，以空格分隔，表示第 $i$ 个人的初始坐标。

## 输出格式

输出一个整数，表示所有人恰好在 $T$ 回合后同时到达原点的移动方式组合数对 $modulo$ 取余的结果。  
如果无论如何都无法让所有人同时到达原点，则输出 $0$。  
输出后请换行。

## 提示

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：【题解】[ARC012D] Don't worry. Be Together

- 作者：HomuraAkemi（UID 1278823）
- 发布时间：2024-11-11 21:36
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ydby45xu

感谢鱼鱼的帮助/qq

答案显然为多个

$$[x^ay^b](x+x^{-1}+y+y^{-1})^T$$

之积。

神仙的转化就是，**注意到**，

$$x+x^{-1}+y+y^{-1}=(x+y)(1+1/xy)$$

然后所求即为


$$[x^ay^b]\sum_{0\le i\le T}{T\choose i} x^iy^{T-i}\sum_{0\le j\le T}{T\choose j} (xy)^{-j}$$

注意到，当且仅当，$i-j=a$ 且 $T-i-j=b$ 时有贡献。解至多有一个，不难直接求出。

对任意模数的处理是平凡的（Dirichlet 定理），这里不再赘述。

启示是，在处理此类问题时可以考虑因式分解，让形式变得更好看。另一篇题解提供了几何意义上理解的角度。

---

### 题解 2：题解：AT_arc012_4 [ARC012D] Don't worry. Be Together

- 作者：Bychance（UID 1036627）
- 发布时间：2026-07-30 19:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s7ypyzxm

感谢 [青白老师](https://www.luogu.com.cn/user/359270) 教我推式子。上一次推式子还是在[上一次](https://www.luogu.com.cn/article/cpfxibav)。

首先肯定要枚举终点 $(x, y)$，然后对于每一个 $(x_i, y_i)$，我们设 $dx = \left\vert x - x_i \right\vert$，$dy = \left\vert y - y_i \right\vert$，这是这个点必须要走的，但是由于 $m$ 可能大于 $dx + dy$，于是多余的步数我们来回走。

设在横向来回走 $a$ 步，在纵向来回走 $b$ 步，则有

$$
a + b = \frac{m - dx - dy}{2}
$$

则我们最终会向右走 $dx + a$ 步，向左 $a$ 步，向上 $dy + b$，向右 $b$ 步。

所以这个点走到终点的方案数则为 

$$
\sum_{a = 0}^{\frac{m - dx - dy}{2}}\binom{m}{dx + a}\binom{m - dx - a}{a}\binom{m - dx - 2a}{\frac{m - dx - dy}{2} - a}
$$

我们发现三个组合式里都有变量 $a$，这不好，于是我们想要套路地提一些常数使它变成一个只含有两个组合式的东西，这样我们就可以使用一些化简技巧来化简。

所以，原式可化为

$$
\sum_{a = 0}^{\frac{m - dx - dy}{2}}\binom{m}{\frac{m - dx - dy}{2}}\binom{\frac{m - dx - dy}{2}}{a}\binom{m - \frac{m - dx - dy}{2}}{dx + a}\\=\binom{m}{\frac{m - dx - dy}{2}} \sum_{a = 0}^{\frac{m - dx - dy}{2}}\binom{\frac{m - dx - dy}{2}}{a}\binom{\frac{m + dx + dy}{2}}{dx + a}
$$

发现后面两个组合式的下面都有 $a$，于是我们套路地想到范德蒙德卷积的形式，于是把其中一个 $a$ 化成负的形式，然后范德蒙德卷积。

$$
\binom{m}{\frac{m - dx - dy}{2}} \sum_{a = 0}^{\frac{m - dx - dy}{2}}\binom{\frac{m - dx - dy}{2}}{a}\binom{\frac{m + dx + dy}{2}}{\frac{m + dx + dy}{2} - dx - a}\\=\binom{m}{\frac{m - dx - dy}{2}} \sum_{a = 0}^{\frac{m - dx - dy}{2}}\binom{\frac{m - dx - dy}{2}}{a}\binom{\frac{m + dx + dy}{2}}{\frac{m - dx + dy}{2} - a}\\=\binom{m}{\frac{m - dx - dy}{2}} \binom{m}{\frac{m - dx + dy}{2}}
$$

然后对于所有点，方案即为

$$
\sum_i^n\binom{m}{\frac{m - dx_i - dy_i}{2}} \binom{m}{\frac{m - dx_i + dy_i}{2}}
$$

发现 $x$ 和 $y$ 纠缠在一起很难快速简便计算，于是换元（这一步等价于其他题解中的**旋转坐标系**）。

不妨令 $u_i = dx_i + dy_i$，$v_i = dx_i - dy_i$，则原式变为

$$
\sum_u^n \sum_v^n \binom{m}{m - u_i}\binom{m}{m - v_i}\\ = \sum_u^n\binom{m}{m - u_i}\sum_v^n\binom{m}{m - v_i}
$$

于是做完了。

---

### 题解 3：题解：AT_arc012_4 [ARC012D] Don't worry. Be Together

- 作者：N_z_（UID 320087）
- 发布时间：2025-04-22 09:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cd808bmu

来一手大力推式子。

不妨设 $X,Y\ge0$，枚举 $i$ 表示一共向上多少步，我们可以得到：

$$
\begin{aligned}
&\sum_i \binom{T}{X+2i}\binom{X+2i}{i}\binom{T-X-2i}{\frac{T-X-2i+Y}{2}}\\
=&\sum_i\frac{T!}{i!(X-i)!(\frac{T-X-2i+Y}{2})!(\frac{T-X-2i-Y}{2})!}\\
=&\sum_i\frac{T!\binom{\frac{T-X-Y}{2}}{i}\binom{\frac{T+X+Y}{2}}{X+i}}{(\frac{T-X-Y}{2})!(\frac{T+X+Y}{2})!}\\
=&\frac{T!}{(\frac{T-X-Y}{2})!(\frac{T+X+Y}{2})!}\sum_i\binom{\frac{T-X-Y}{2}}{i}\binom{\frac{T+X+Y}{2}}{X+i}\\
=&\frac{T!}{(\frac{T-X-Y}{2})!(\frac{T+X+Y}{2})!}\sum_i\binom{\frac{T-X-Y}{2}}{i}\binom{\frac{T+X+Y}{2}}{\frac{T-X+Y}{2}-i}\\
=&\frac{T!}{(\frac{T-X-Y}{2})!(\frac{T+X+Y}{2})!}\binom{T}{\frac{T-X+Y}{2}}\\
=&\frac{(T!)^2}{(\frac{T-X-Y}{2})!(\frac{T-X+Y}{2})!(\frac{T+X-Y}{2})!(\frac{T+X+Y}{2})!}
\end{aligned}
$$

于是处理一下阶乘与阶乘逆即可。

<https://atcoder.jp/contests/arc012/submissions/65100477>

---

### 题解 4：ARC012D 题解

- 作者：Francais_Drake（UID 546086）
- 发布时间：2023-01-15 08:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z8dtrlua

### 题意
有 $n$ 个点，第 $i$ 个点的横纵坐标为 $(x_i,y_i)$。每一步可以向上/下/左/右走一步。设 $f(i)$ 为从原点开始走 $T$ 步刚好能到达 $(x_i,y_i)$ 的方案数，求 $\prod_{i=1}^n f(i)\bmod mod$。$1\le mod\le 10^9+7;n,T\le 10^5;|x_i|,|y_i|\le 10^6$。
### 解法
如果考虑在 $x/y$ 轴方向正向/反向走了多少步的情况，则和式难以化简。（虽然也可以推出正确的结论）

考虑将整个坐标系逆时针旋转 45 度，将某个点 $(x,y)$ 对应到新坐标系上的 $(y+x,y-x)$，则在原图上向左/上/右/下走一步对应了在新的坐标系上向左上/右上/右下/左下走一步，新的坐标系上每次可以从某个点 $(x,y)$ 走到 $(x\pm 1,y\pm 1)$ 的位置。此时每走一步对横纵坐标的贡献互不影响，所以可以把横纵坐标的变化分别独立出来看，则走 $T$ 步到新坐标系上的点 $(X,Y)$ （令 $X,Y\ge 0$）的方案数为 $\binom{T}{\frac{T-X}2}\binom{T}{\frac{T-Y}2}$。

![](https://cdn.luogu.com.cn/upload/image_hosting/c4cegtkd.png)

注意模数不一定为质数，考虑将最后的答案写成 $\prod_{i=2}i^{c_i}$ 的形式，则上面的组合数可以拆成某个阶乘除以某个阶乘的形式，乘/除某个阶乘等效于对 $c$ 前缀加/前缀减，最后处理整个答案时将每个 $i$ 分解质因数以快速计算 $\prod i^{c_i}$。
### 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
const int maxn=1000010;
int n,m,i,j,t,x,y,u,w,a=1;
int v[maxn],p[maxn],d[maxn];
long long pw[maxn];
inline int Pow(int d,long long z){
	int r=1;
	do{
		if(z&1) r=(1LL*r*d)%m;
		d=(1LL*d*d)%m;
	}while(z>>=1);
	return r;
} 
int main(){
	for(i=2;i<maxn;++i){
		if(!v[i]) v[i]=p[++t]=i; 
		for(j=1;j<=t;++j){
			u=p[j];
			if(v[i]<u||i*u>=maxn) break;
			v[i*u]=u;
		}
	} 
	scanf("%d%d%d",&n,&t,&m);
	while(n--){
		scanf("%d%d",&x,&y);
		u=x+y; w=x-y;
		if(u<0) u=-u;
		if(w<0) w=-w;
		if(u<w) swap(u,w); 
		if(t<u||(u^t)&1){
			printf("0\n");
			return 0;
		}
		x=(t-u)>>1; y=(t-w)>>1;
		d[t]+=2; --d[x]; --d[y];
		--d[t-x]; --d[t-y];
	}
	x=0;
	for(i=maxn-1;i;--i){
		if(!(x+=d[i])) continue;
		for(u=i;u!=1;){
			w=v[u]; y=0;
			while(v[u]==w) ++y,u/=w;
			pw[w]+=1LL*y*x;
		}
	}
	for(i=2;i<maxn;++i){
		if(!(u=pw[i])) continue;
		a=(1LL*a*Pow(i,u))%m;
	}
	printf("%d\n",a);
	return 0;
}
```

---

### 题解 5：[ARC012D] Don't worry. Be Together

- 作者：_fairytale_（UID 280999）
- 发布时间：2025-02-01 03:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yrhafqy1

首先每个人独立，对于每个人我们求的是这种形式的式子：

$$
\begin{aligned}
&[x^{a}y^{b}](x+\dfrac{1}{x}+y+\dfrac{1}{y})^T\\
=&[x^{a}y^{b}](x+y)^T(1+\dfrac{1}{xy})^T\\
\end{aligned}
$$

转化成，从 $(0,0)$ 开始要么往上要么往右走 $T$ 步，然后还有 $T$ 步要么不动要么往左下角走，到 $(a,b)$ 的走法方案数。

显然前 $T$ 步要走到 $y=x-a+b$ 这条直线上，我们又有 $x+y=T$，所以最后走到的 $(x,y)$ 是唯一的，解得

$$\begin{cases}
x=\dfrac{a-b+T}{2}\\
y=\dfrac{b-a+T}{2}\\
\end{cases}$$

最后走的 $T$ 步贡献是 ${T\choose x-a}$，所以单个人的方案数是 ${T\choose x}{T\choose x-a}$。最后把所有人的方案数乘起来即可。

对组合数的处理，可以先处理出每个数在答案中的指数，然后计算每个质数在答案中的指数。

```cpp
int main() {
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>T>>mod;
	auto mulfac=[&](int x,int op)->void{
		c[1]+=op;
		c[x+1]-=op;
	};
	auto mulC=[&](int n,int m)->void{
		if(n<0||m<0||n<m){
			cerr<<"invalid\n";
			cout<<"0\n";
			exit(0);
		}
		mulfac(n,1),mulfac(m,-1),mulfac(n-m,-1);
	};
	for(int i=1,a,b;i<=n;++i){
		cin>>a>>b;
		a=abs(a),b=abs(b);
		if(a<b)swap(a,b);
		if((a-b+T)%2){
			cout<<"0\n";
			return 0;
		}
		int x=(a-b+T)/2; 
		mulC(T,x),mulC(T,x-a);
	}
	rep(i,2,1000000){
		c[i]+=c[i-1];
		int x=i;
		for(int j=2;j*j<=x;++j){
			if(x%j==0){
				while(x%j==0)x/=j,a[j]+=c[i]; 
			}
		}
		if(x!=1)a[x]+=c[i];
	}
	int ans=1;
	rep(i,1,1000000)ans=1ll*ans*qp(i,a[i])%mod;
	cout<<ans<<'\n';
	return 0;
}
```

---

