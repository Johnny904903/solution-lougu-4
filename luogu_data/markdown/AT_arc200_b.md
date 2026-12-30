# AT_arc200_b [ARC200B] LCM

- 难度：提高+/省选−（difficulty=4）
- 标签：数论, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc200_b

## 题目描述

给定正整数 $A_1, A_2, A_3$。

请判断是否存在满足以下所有条件的正整数组 $(X_1, X_2)$，如果存在，请给出一组解。

- $X_1$ 是一个十进制下有 $A_1$ 位的整数。
- $X_2$ 是一个十进制下有 $A_2$ 位的整数。
- $X_1$ 和 $X_2$ 的最小公倍数是一个十进制下有 $A_3$ 位的整数。

给定 $T$ 组测试数据，请分别输出每组的答案。

## 输入格式

输入以如下格式从标准输入读入。

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据格式如下：

> $A_1\ A_2\ A_3$

## 输出格式

请按顺序为每组测试数据输出答案，每组一行。

对于每组测试数据，如果不存在满足条件的 $(X_1, X_2)$，请输出 `No`。

否则，请输出满足条件的 $(X_1, X_2)$，格式如下：

> Yes $X_1$ $X_2$

如果存在多组满足条件的 $(X_1, X_2)$，输出任意一组均可。

## 样例

### 样例输入 #1

```text
3
4 3 5
1 1 7
8 6 11
```

### 样例输出 #1

```text
Yes
2025 200
No
Yes
20250615 200200
```

## 提示

### 数据范围

- $1 \leq T \leq 17^3$
- $1 \leq A_1, A_2, A_3 \leq 17$
- 输入的所有数均为整数

### 样例解释 1

对于第 $1$ 组测试数据，取 $(X_1, X_2) = (2025, 200)$，则 $X_1$ 和 $X_2$ 的最小公倍数为 $16200$，满足条件。其他如 $(X_1, X_2) = (2025, 125), (7777, 231)$ 等也满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_arc200_b [ARC200B] LCM

- 作者：WorldMachine（UID 879904）
- 发布时间：2025-06-19 09:11
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/30pw6oi5

注意力不够惊人该怎么做这道题？

下文用 $A,B,C$ 代替原文的 $A_1,A_2,A_3$。

考虑构造 $p\times 10^w$ 的形式，其中 $p$ 是素数。

若 $C<\max(A,B)$ 或 $C>A+B$ 则无解。

首先判掉 $A+B=C$ 的情况，直接构造两个尽可能大的 $A$ 位素数和 $B$ 位素数即可。

否则令 $w=A+B-C-1$，找到两个尽可能小的 $A-w$ 位素数和 $B-w$ 位素数，再乘上 $10^w$ 即可。

注意找到的数如果相同的话还需要继续往后面找。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
typedef __int128 lll;
int T, a, b, c;
const int base[] = {2, 325, 9375, 28178, 450775, 9780504, 1795265022};
int qpow(int a, int b, const int p) {
	int c = 1;
	while (b) { if (b & 1) c = (lll)c * a % p; a = (lll)a * a % p, b >>= 1; }
	return c;
}
bool millerRabin(const int n) {
	if (n < 3 || !(n & 1)) return n == 2;
	int u = n - 1, t = 0, v;
	while (!(u & 1)) u >>= 1, t++;
	for (int a : base) {
		v = qpow(a, u, n);
		if (v == 1 || v == n - 1 || !v) continue;
		for (int i = 1; i <= t; i++) {
			v = (lll)v * v % n;
			if (v == n - 1 && i != t) { v = 1; break; }
			if (v == 1) return 0;
		}
		if (v ^ 1) return 0;
	}
	return 1;
}
int pw10(int x) { int y = 1; for (int i = 1; i <= x; i++) y *= 10; return y; }
int findp(int x) { while (!millerRabin(x)) x++; return x; }
int findpp(int x) { while (x && !millerRabin(x)) x--; return x; }
int cnt10(int x) { int y = 0; while (x) x /= 10, y++; return y; }
signed main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> T;
	while (T--) {
		cin >> a >> b >> c;
		if (c == a + b) {
			int px = findpp(pw10(a) - 1), py = findpp(pw10(b) - 1);
			if (!px || !py) { cout << "No\n"; continue; }
			if (px == py) py = findpp(py - 1);
			if (!py) { cout << "No\n"; continue; }
			if (cnt10(px) != a || cnt10(py) != b || cnt10(px * py) != c) cout << "No\n";
			else cout << "Yes\n" << px << ' ' << py << '\n';
			continue;
		}
		if (max(a, b) > c || a + b - 1 < c) { cout << "No\n"; continue; }
		int w = a + b - c - 1, d = a - w, e = b - w;
		int px = findp(pw10(d - 1)), py = findp(pw10(e - 1));
		if (px == py) py = findp(py + 1);
		int pw = pw10(w), x = px * pw, y = py * pw;
		cout << "Yes\n" << x << ' ' << y << '\n';
	}
}
```

---

### 题解 2：ARC200B 题解

- 作者：DHeasy（UID 528325）
- 发布时间：2025-06-18 14:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/npdgcggy

怎么是简单分讨题。

令 $f(a)$ 表示 $a$ 的位数。则有 $f(a)+f(b)\ge f(\text{lcm}(a, b))$。

于是我们分类讨论 $A_1,A_2,A_3$。

### 1. $A_1+A_2\lt A_3$

因为有 $f(X_1)+f(X_2)=A_1+A_2\ge f(\text{lcm}(X_1, X_2))=A_3$，所以此时一定不行。

### 2. $\max(A_1,A_2)\gt A_3$

因为 $\text{lcm}(X_1, X_2)\ge \max(X_1,X_2)$，所以 $A_3$ 一定大于等于 $\max(A_1,A_2)$，此时也一定不行。

### 3. $A_1+A_2\gt A_3$

不妨令 $A_1\ge A_2$，则我们可以构造 $X_1=10^{A_1-1},X_2=10^{A_2}-10^{A_1+A_2-A_3-1}$，证明如下：

> $X_2$ 可以写成 $\underbrace{99\cdots9}_{A_3-A_1+1 个}\underbrace{00\cdots0}_{A_1+A_2-A_3-1 个}$。
> 
> 那么 $\text{lcm}(X_1,X_2)=\underbrace{99\cdots9}_{A_3-A_1+1 个}\underbrace{00\cdots0}_{A_1-1 个}$，显然有 $A_3$ 位。

### 4. $A_1+A_2=A_3$

#### 4.1. $A_1=A_2$

构造两个互质且足够大的数即可，比如令 $X_1=10^{A_1}-1,X_2=10^{A_2}-2$。

#### 4.2. $A_1\not=A_2$

不妨设 $A_1\gt A_2$，可以构造 $X_1=10^{A_1}-1,X_2=2^k$，其中 $k\in \N$ 且 $f(2^k)=A_2,f(2^{k+1})=A_2+1$，证明如下：

> 显然 $X_1,X_2$ 互质，所以 $\text{lcm}(X_1,X_2)=X_1\times X_2=10^{A_1}X_2-X_2=10^{A_1}(X_2-\frac{X_2}{10^{A_1}})$。
> 
> 因为 $X_2\lt 10^{A_1}=10^{A_2}$，则有 $X_2-\frac{X_2}{10^{A_1}}\gt X_2-1$。
> 
> 又因为 $f(X_2-1)=f(X_2),\gcd(X_2-1,10^{A_1})=1$，则 $f((X_2-1)\times 10^{A_1})=A_1+A_2=A_3$。
>
> 那么 $(X_2-1)\times 10^{A_1}\lt\text{lcm}(X_1,X_2)\lt 10^{A_1}\times 10^{A_2}=10^{A_1+A_2}$。
>
> 所以 $f((X_2-1)\times 10^{A_1})\le f(\text{lcm}(X_1,X_2))\lt f(10^{A_1+A_2})$，即 $f(\text{lcm}(X_1,X_2))=A_3$，符合题意。

### 代码


```cpp
#include<bits/stdc++.h>
#define ll long long
#define re register
#define fi first
#define se second
using namespace std;
inline ll read(){
	ll res=0ll,f=1;
	char c;
	for(;(c=getchar())<'0'||c>'9';c=='-'?f=-f:0);
	while(c>='0' && c<='9') res=(res<<1) + (res<<3) + c-'0',c=getchar();
	return res*f;
}
inline ll Max(re ll x,re ll y){return x>y?x:y;}
inline ll Min(re ll x,re ll y){return x<y?x:y;}
inline void cmax(re auto &x,re auto y){x=Max(x,y);}
inline void cmin(re auto &x,re auto y){x=Min(x,y);}
/*-----------------*/
int T,a,b,c;
inline int cnt(re ll k){
	int c=0;
	while(k) c++,k/=10;
	return c;
}
inline void solve(){
	if(Max(a,b)>c) printf("No\n");
	else if(a+b<c) printf("No\n");
	else if(a+b>c){
		printf("Yes\n1");
		for(re int i=1;i<a;i++) putchar('0');
		putchar(' ');
		for(re int i=1;i<=c-a+1;i++) putchar('9');
		for(re int i=c-a+2;i<=b;i++) putchar('0');
		putchar('\n');
	}
	else if(a==b){
		printf("Yes\n");
		for(re int i=1;i<=a;i++) putchar('9');
		putchar(' ');
		for(re int i=1;i<b;i++) putchar('9');
		printf("8\n");
	}
	else if(a>b){
		printf("Yes\n");
		for(re int i=1;i<=a;i++) putchar('9');
		ll k=1;
		while(cnt(k)<=b) k*=2;
		k/=2;
		printf(" %lld\n",k);
	}
	else{
		printf("Yes\n");
		ll k=1;
		while(cnt(k)<=a) k*=2;
		k/=2;
		printf("%lld ",k);
		for(re int i=1;i<=b;i++) putchar('9');
		putchar('\n');
	}
}
int main(){
	T=read();
	while(T--){
		a=read();b=read();c=read();
		solve();
	}
	return 0;
}
```

---

### 题解 3：构造降大智了 || solution - AT_arc200_b

- 作者：littlebug（UID 541634）
- 发布时间：2025-06-16 22:53
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7t0ztull

原来这么简单，降大智了。

---

## Solution

无解是容易的，显然因为 lcm 的性质，如果 $c < a$ 或 $c < b$ 肯定不行；其次考虑 $a,b$ 的 lcm 能达到的最大位数为 $a+b$，所以 $c > a+b$ 也不行。

接下来只考虑有解的情况。

如果 $a + b = c$，注意到 $a,b$ 互质是一定能构造出方案的，也就是要使两者 gcd 为 $1$。

因为 $10^k$ 的因数只有 $2,5$，所以只要让两个数中一个只有 $2,5$ 两个因数，另一个没有就可以了。

具体地，可以选择 $8 \times 10^{a-1}$ 和 $8 \times 10^{b-1} + 1$ 这两个数，显然满足条件，而且两个 $8$ 相乘一定能足够进位（如果不进位，那么得到的是一个 $a+b-1$ 位的数）。

然后是 $a + b > c$ 的情况，扣几个 $10$ 出来作为公因数就可以了，不过同时要注意不要让其它的 $2,5$ 因数混进来。

具体地，$a$ 可以取 $10^{a-1}$，$b$ 为了不包含多余的因数 $2,5$，可以取 $10^b - 10^{a+b-c-1}$，这样显然不会产生进位（因为是 $1$ 乘上某个数）。

当然还有很多种构造方案，可是有入在赛时一种也没想出来 qwq！

## Code

```cpp
int a,b,c,pw[50];

il void solve()
{
    read(a,b,c);
    bool swp=(a>b && (swap(a,b),1));
    
    if(c<a || c<b || c>a+b) return write((string)"No",'\n');
    write((string)"Yes",'\n');
    
    int a1,b1;
    if(c==a+b) a1=8*pw[a-1],b1=8*pw[b-1]+1;
    else a1=pw[a-1],b1=pw[b]-pw[a+b-c-1];
    
    swp && (swap(a1,b1),1);
    return write(a1,b1,'\n');
}

il void init()
{
    pw[0]=1;
    rep(i,1,40) pw[i]=pw[i-1]*10;
}
```

---

华风夏韵，洛水天依！

---

### 题解 4：题解：[ARC200B] LCM

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-06-17 19:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6gbc3y9v

首先，如果有解，当且仅当 $\max(a_1, \, a_2) \le a_3 \le a_1 + a_2$。  
因为 $\max(x_1, \, x_2) \le [x_1, \, x_2] \le x_1 \times x_2$。

之后考虑这样的形式：$x_1 = 10^{a_1}, \, x_2 = \underbrace{9 \dotsb 9}_{(a_3 - a_1 + 1) \text{ times }}\underbrace{0 \dotsb 0}_{(a_1 + a_2 - a_3 - 1) \text{ times }} = 10^{a_2+1}-10^{a_1+a_2-a_3}$。

但是有些情况这样是不可行的：

- $a_3 = \max(a_1, \, a_2)$，此时 $x_2$ 改成 $10^{a_2}$。
- $a_3 = a_1 + a_2$，此时 $x_1$ 改成 $7 \times 10^{a_1}$。

但这样你会喜提 $2$ 个 WA。为什么呢？

是因为 $a_3 = a_1 + a_2$ 时，有可能 $7 \mid x_2$，此时输出不可取。  
经检验，当且仅当 $6 \mid a_2$ 时可能会使 $7 \mid x_2$。

那么特判一下，此时输出时再给 $x_2$ 减 $1$ 即可。

~~于是我就这样成功吃了 $3$ 单罚单……~~

综上，此题解法如下：

- $a_3 = \max(a_1, \, a_2)$ 时，$x_1 = 10^{a_1}, \, x_2 = 10^{a_2}$。
- $a_3 = a_1 + a_2$ 时，$x_1 = 7 \times 10^{a_1}, \, x_2 = 10^{a_2 + 1} - 1$。
  - 特殊情况：$6 \mid a_2$。此时 $x_2 = 10^{a_2 + 1} - 2$。
- 一般情况：$x_1 = 10^{a_1}, \, x_2 = 10^{a_2+1}-10^{a_1+a_2-a_3}$。

---

### 题解 5：ARC200B 题解

- 作者：Gapple（UID 481437）
- 发布时间：2025-07-26 10:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2uy7pfjg

给一个比较暴力的做法。

首先，肯定是先固定 $X_1$，再求出 $X_3$，最后求出 $X_2$。

因为限制位数，所以想要有一个可以快速调整位数的形式，那可以令 $X_1, X_2, X_3$ 只有质因子 $2$。

但是这样的话 $X_3$ 比较难以调整，所以加一个质因子，令 $X_1, X_2, X_3$ 只有质因子 $2$ **和** $3$。

然后求 $X_3$，我们考虑给 $X_1$ 乘几个 $2$ **或** $3$，此时 $X_2$ 的一个质因子的个数就固定了（乘的哪个，哪个就固定）。枚举 $X_2$ 另一个质因子的数量即可。

[代码](https://atcoder.jp/contests/arc200/submissions/67899949)。

---

### 题解 6：AT_arc200_b [ARC200B] LCM

- 作者：StayAlone（UID 409236）
- 发布时间：2025-06-18 23:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s2q16kbs

首先想到，一个很大的 $n$ 位数乘一个很大的 $m$ 位数会得到一个 $n+m$ 位数。

于是可以这样构造：构造一个足够大的 $A_1$ 位数和 $A_2$ 位数，使得它们的 $\gcd$ 等于 $10^{A_3-A_1-A_2}$。

令 $X_1=10^{A_3-A_1-A_2}p,X_2=10^{A_3-A_1-A_2}q$，则 $\gcd(p, q) = 1$。

如果能找到一个大质数 $p$，那么 $q$ 就可以随便构造了。

而我们知道质数密度为 $\mathcal O(\frac{1}{\ln V})$，使用 Miller-Rabin 判断，从 $10^x$ 开始减少直到获得一个质数。对于每个 $x$ 预处理一个大质数出来，$q$ 随便找找就行了。

[AC record](https://atcoder.jp/contests/arc200/submissions/66815079)

```cpp
il void solve() {
    int a, b, c; read(a, b, c);
    if (c < min(a, b) || c > a + b) return puts("No"), void();
    ll w = a + b - c;
    if (w > a || w > b) return puts("No"), void();
    ll p = pre[a - w], q = pw[b - w];
    while (__gcd(p, q) ^ 1) --q;
    p *= pw[w]; q *= pw[w];
    printf("Yes\n%lld %lld\n", p, q);
}

int main() {
    pw[0] = 1;
    rep1(i, 1, 17) pw[i] = pw[i - 1] * 10;
    rep1(i, 1, 17) --pw[i];
    pre[0] = 1;
    rep1(i, 1, 17) {
        pre[i] = pw[i];
        while (!isPrime(pre[i])) --pre[i];
    }
    for (int T = read(); T--; ) solve();
    return 0;
}
```

---

### 题解 7：AT arc200 B - LCM 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2025-06-18 15:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u3qbszll

本场比赛的通过率最高的题目，但个人觉得并不是最简单的。

先要排除绝对无解的情况，即 $\max(a_1,a_2)\gt a_3$ 和 $a_1+a_2\lt a_3$。

剩下的情况都有解。但是需要考虑 $\text{lcm}$ 很麻烦。于是不妨先考虑最简单的情况，即 $x_1,x_2$ 互质。此时 $\text{lcm}$ 等价于 $x_1x_2$。当 $a_1+a_2=a_3$ 时，$x_1$ 和 $x_2$ 可以取对应位数最大的质数。注意当 $a_1=a_2$ 时要让两个数互异，需要特殊判断。

然后会发现剩下许多情况都是 $a_1+a_2\gt a_3$，但是有一个操作可以消去大于号的影响。令 $k=a_1+a_2-a_3$，那么可得 $(a_1-k)+(a_2-k)=(a_3-k)$。往每个数后面添 $k$ 个 $0$ 满足 $\text{lcm}$ 的性质。接下来步骤可以规约到 $a_1+a_2=a_3$。

还有一种情况是 $a_1=a_3$ 或 $a_2=a_3$，这种情况较为简单，在 $x_1=1,x_2=1$ 后面分别添 $a_1-1,a_2-1$ 个 $0$ 就好了。

[code](https://atcoder.jp/contests/arc200/submissions/66807636)

---

### 题解 8：题解：AT_arc200_b [ARC200B] LCM

- 作者：luogu_gza（UID 301255）
- 发布时间：2026-10-04 18:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6utucy8h

题解区扫了一眼怎么没这个做法。

考虑先判掉 $\max(A_1,A_2)=A_3$ 的情况，令 $X_1=10^{A_1-1},X_2=10^{A_2-1}$ 即可。

首先先确定两个数的 gcd 的位数 $g=A_1+A_2-A_3$，显然若 $g < 0$ 或 $g > \max(A_1,A_2)$ 无解。你给两个数后面都塞 $g$ 个 $0$ 后，问题转化为了给定 $a,b$ 要求构造两个位数为 $a,b$ 的数使得它们互质。

考虑这样一个暴力，先令 $X_1=10^a-1,X_2=10^b-1$，接下来若 $\gcd(X_1,X_2) \neq 1$ 就令 $X_2 \gets X_2-1$ 直到 $\gcd(X_1,X_2)=1$。

容易发现这在给定的数据范围内都可以完成任务。

代码：

```cpp
int x,y,z;
int pw[18];
string to_string(__int128 x)
{
  string s="";
  while(x) s.pb(x%10+'0'),x/=10;
  reverse(s.begin(),s.end());
  return s;
}
void main(){
  pw[0]=1;
  fo(i,1,17) pw[i]=pw[i-1]*10;
  MT
  {
    x=R,y=R,z=R;
    int g=x+y-z;
    if(max(x,y)==z) puts("Yes"),write(pw[x-1]),pc(' '),write(pw[y-1]),puts(""); 
    else if(g>=0&&(g<=x&&g<=y))
    {
      puts("Yes");
      x-=g,y-=g;
      int p1=pw[x]-1,p2=pw[y]-2;
      while(gcd(p1,p2)!=1) p2--;
      p1*=pw[g],p2*=pw[g];
      string s=to_string((__int128)p1*p2/__gcd(p1,p2));
      if(s.size()!=z) puts("ERR"),exit(1);
      write(p1);
      pc(' ');
      write(p2);
      puts("");
    }
    else puts("No");
  }
}
```

---

### 题解 9：题解：AT_arc200_b [ARC200B] LCM

- 作者：DgNeHzL77777（UID 1392493）
- 发布时间：2025-08-31 20:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zj40q2l2

考虑打表。
## 做法

显然 $c<\max(a,b)$ 或 $c>a+b$ 时无解，其余情况有解。然后我们考虑打表，但是肯定不能枚举 $10^{17}$ 次方所有数，所以我们考虑一个更聪明的打表方法。注意到我们可以通过往数字后面加 $0$ 来使最小公倍数位数变少，所以对于 $a+b>c$，我们一定可以转化为 $a+b=c$ 的情况，然后再在 $x$ 和 $y$ 后面添 $a+b-c$ 个 $0$。

然后考虑如何打表，注意到 $200\ldots\times 500\ldots=1000\ldots$，我们后面的打表就是基于这个的。我们修改参数，使得这两个数互质，但总有一些不互质的，这时候我们特判掉即可。

::::info[打表]
```cpp
	int fx=2;
	for(int i=1; i<=17; ++i) {
		int fy=5;
		for(int j=1; j<i; ++j)fy*=10;
		for(int j=i; j<=17; ++j) {
			int nx=fx+1,ny=fy+3;//我们在这里随机修改，直到合适为止，然后下边把不互质的特判掉即可。
			if(i==1)nx-=1;
			if(j==1)ny-=3;
			if(__gcd(nx,ny)!=1) {
				cout<<"WSSB: "<<__gcd(nx,ny)<<"\n";
				nx+=2;
			}
			if(__gcd(nx,ny)!=1) {
				cout<<"WSSB!!\n";
			}
			x[i][j]=nx;
			y[i][j]=ny;
			fy*=10;
		}
		fx*=10;
	}
```
::::

然后发现这样写无法处理 $b=c$ 的情况，注意到此时 $x$，$y$ 可都为 $10$ 的整数次幂。所以我们的表要额外增加一行 $1$，然后这样会多一个 $0$，下面特判一下就好了。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int T;
int x[20][20],y[20][20];
int fac[20];
signed main() {
	int fx=2;
	for(int i=0; i<=17; ++i) {
		int fy=5;
		for(int j=1; j<i; ++j)fy*=10;
		for(int j=i; j<=17; ++j) {
			int nx=fx+1,ny=fy+3;
			if(i==1)nx-=1;
			if(j==1)ny-=3;
			if(!i)nx=1;
			if(!j)ny=1;
			if(__gcd(nx,ny)!=1) {
				nx+=2;
			}
			if(__gcd(nx,ny)!=1) {
				cout<<"WSSB!!\n";
			}
			x[i][j]=nx;
			y[i][j]=ny;
			fy*=10;
		}
		if(i)fx*=10;
	}
	fac[0]=1;
	for(int i=1; i<=17; ++i)fac[i]=fac[i-1]*10;
	cin>>T;
	while(T--) {
		int a,b,c;
		cin>>a>>b>>c;
		if(c<a||c<b||c>a+b) {
			cout<<"No\n";
			continue;
		}
		cout<<"Yes\n";
		bool sw=0;
		int z=a+b-c;
		a-=z,b-=z,c-=z;
		if(a>b)sw=1,swap(a,b);
		int xx=x[a][b],yy=y[a][b];
		if(sw)swap(xx,yy);
		xx*=fac[z],yy*=fac[z];
		if(a==0)xx/=10,yy/=10;
		cout<<xx<<" "<<yy<<"\n";
	}
	return 0;
}
```

---

