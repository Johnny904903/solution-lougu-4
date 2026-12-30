# AT_arc203_c [ARC203C] Destruction of Walls

- 难度：提高+/省选−（difficulty=5）
- 标签：组合数学, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc203_c

## 题目描述

有一个由 $H$ 行 $W$ 列组成的网格状房间。每两个共享边的相邻房间之间都有一堵墙。
如果你在房间 $A$，房间 $B$ 与房间 $A$ 在上下左右方向上相邻，并且 $A$ 与 $B$ 之间的墙被拆除，则你可以从房间 $A$ 移动到房间 $B$。

请计算满足以下条件的 $K$ 面墙的组合的总数，并将答案对 $998244353$ 取模：

- 拆除选中的所有墙后，可以从最左上角的房间经过若干房间移动到最右下角的房间。

对于每个输入文件，需要解答 $T$ 个测试用例。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $case_1$  
> $case_2$  
> $\vdots$  
> $case_T$

每个测试用例的格式如下：

> $H$ $W$ $K$

## 输出格式

请输出共 $T$ 行答案。第 $t$ 行输出第 $t$ 个测试用例满足条件的 $K$ 面墙组合数对 $998244353$ 取模的结果。

## 样例

### 样例输入 #1

```text
6
2 2 1
2 2 3
2 2 2
2 2 4
200000 200000 400000
2 203 203
```

### 样例输出 #1

```text
0
4
2
1
387815582
203
```

## 提示

### 限制条件

- $1 \leq T \leq 2 \times 10^5$
- $2 \leq H \leq 2 \times 10^5$
- $2 \leq W \leq 2 \times 10^5$
- $0 \leq K \leq H+W$
- 输入的所有值均为整数

### 样例解释 1

对于第 $1$ 个测试用例，无论拆除哪一面墙，都无法从左上角房间移动到右下角房间。对于第 $2$ 个测试用例，从 $4$ 面墙中任意选择 $3$ 面拆除后，可以从左上角房间移动到右下角房间。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：[ARC203C] Destruction of Walls 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2025-08-04 22:13
- 点赞：21
- 原文链接：https://www.luogu.com.cn/article/zvf63hbo

Upd on 8.11：将 $H, W$ 与 $n, m$ 统一为了 $H, W$。

看到 $\bf 0 \le K \le H + W$ 就显然分讨了。

- Case 1：$K \lt H + W - 2$
  
  此时显然无解。

- Case 2：$K = H + W - 2$

  此时答案即为从 $(1, 1)$ 走到 $(H, W)$ 的方案数，即 $\binom{H + W - 2}{H - 1}$。

- Case 3：$K = H + W - 1$

  即在 Case 2 的基础上再选一堵墙拆除。发现对于任意一条从 $(1, 1)$ 到 $(H, W)$ 的路径，都可以选择其余任意一堵墙拆除。故答案为 $\binom{H + W - 2}{H - 1} \cdot \binom{2(H - 1)(W - 1)}{1}$。

- Case 4：$K = H + W$

  发现此时又产生了两种情况。一种是路径长度依旧为 $H + W - 2$，另一种是路径长度为 $H + W$。

  - Case 4.1：路径长度为 $H + W - 2$

    即在 Case 2 的基础上再选两堵墙拆除。尝试延续 Case 3 的做法，答案为 $\binom{H + W - 2}{H - 1} \cdot \binom{2(H - 1)(W - 1)}{2}$。可是发现此时会重复。具体地，当存在一个位置 $(x, y)$ 满足 $(x, y) \to (x + 1, y), (x, y) \to (x, y + 1), (x + 1, y) \to (x + 1, y + 1), (x, y + 1) \to (x + 1, y + 1)$ 四堵墙都被拆除时，这种拆除方案会被路径 $\dots \to (x, y) \to (x + 1, y) \to (x + 1, y + 1) \to \dots$ 与 $\dots \to (x, y) \to (x, y + 1) \to (x + 1, y + 1) \to \dots$ 各计算一次。

    考虑计算被重复计算的方案数。考虑枚举 $(x, y)$，那么这里的答案为 $\sum_{x = 1}^{H - 1} \sum_{y = 1}^{W - 1} \binom{x + y - 2}{x - 1} \cdot \binom{H + W - x - y - 2}{H - x - 1}$。考虑从路径计数意义上化简。假设 $(x, y)$ 和 $(x + 1, y + 1)$ 是一个点，那么上式相当于在计算 $(1, 1)$ 到 $(H - 1, W - 1)$ 的路径数。撤销假设，那么我们要选择路径中的一个点，将它视为 $(x, y)$，插入点 $(x + 1, y + 1)$，并把之后的点向右、向下各移动一个位置。可以选择的点有 $(H + W - 3)$ 个，所以上式化简为 $\binom{H + W - 4}{H - 2} \cdot (H + W - 3)$。

  - Case 4.2：路径长度为 $H + W$

    此时所有墙恰好用完，所以我们只用计算长度为 $H + W$ 的路径数量。当路径长度为 $H + W$ 时，一定走了一次回头路，即一定向上走了一步或向左走了一步。
 
    若向上走了一步，那么在竖直方向上的总步数是 $H + 1$，而在水平方向上的总步数依然是 $W - 1$。发现，如果有一步是向上的，那么它的上一步和下一步都必须是向右的。由于一定存在一步向上，所以我们可以先提前使用两个向右的行动。此时在水平方向还剩下 $W - 3$ 步。我们先假设所有竖直方向上的行动都是向下的，那么此时答案为 $\binom{H + W - 2}{H + 1}$。接下来，我们可以从竖直方向上的第 $2$ 步到第 $H$ 步之间任意选择一步，并将其“反转”，即在这一步前后各加一次向右的行动，并且将这一步修改为向上。所以答案为 $\binom{H + W - 2}{H + 1} \cdot (H - 1)$。
 
    同理，若向左走了一步，那么答案为 $\binom{H + W - 2}{W + 1} \cdot (W - 1)$。
 
  综上所述，这一部分的答案为：

$$$
\binom{H + W - 2}{H - 1} \cdot \binom{2(H - 1)(W - 1)}{2} - \binom{H + W - 4}{H - 2} \cdot (H + W - 3) + \binom{H + W - 2}{H + 1} \cdot (H - 1) + \binom{H + W - 2}{W + 1} \cdot (W - 1)
$$$

代码是好写的，所以这里就不放了。

---

### 题解 2：题解：AT_arc203_c

- 作者：AC_Lover（UID 696279）
- 发布时间：2025-08-04 16:56
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/cy4b7l0n

### [ARC203C](https://atcoder.jp/contests/arc203/tasks/arc203_c)

注意到加粗的 $K\le H+W$，分讨一下：

- $K<H+W-2$

  此时无法形成一条可行的路径，答案为 $0$。

- $K=H+W-2$

  相当于往右下走的格路计数，方案数就是 $\binom{H+W-2}{H-1}$。

- $K=H+W-1$

  相当于格路上随便加一条多余的边，记多余位置 $t=H(W-1)+W(H-1)-(H+W-2)$，方案数：

  $$
  \binom{H+W-2}{H-1}\times t
  $$

- $K=H+W$

  不难发现此时最短路径长度有 $H+W-2$ 和 $H+W$ 两种，分讨：

  - 长度为 $H+W-2$

    先考虑随便加两条边，方案数是：
  
    $$
    \binom{H+W-2}{H-1}\times \binom{t}{2}
    $$
    
    但是这样会算重，考虑一个折角，即
    
    $(i,j)\to (i,j+1)\to (i+1,j+1)$
    
    $(i,j)\to (i+1,j)\to (i+1,j+1)$

    同时出现，那么分别考虑两个折角的时候就会算重。于是容斥掉这种折角，我们将两个折角看做从 $(i,j)\to (i+1,j+1)$ 的向右下的移动方式，这其实相当于把原来格路中的一个 $\rightarrow$ 和 $\downarrow$ 替换成了一个 $\searrow$，剩下 $H+W-2-2=H+W-4$ 个 $\rightarrow,\downarrow$，排列完再往里面插一个 $\searrow$，容斥方案数就是

    $$
    \binom{H+W-4}{H-2}\times (H+W-3)
    $$

  - 长度为 $H+W$
 
    我们令 $\rightarrow \downarrow$ 为正方向，那么这种情况相当于在某个地方 $\uparrow$，然后某处再 $\downarrow$，或是在某个地方 $\leftarrow$，然后某处再 $\rightarrow$，为了方便我们可以只考虑往上走的情况，左同理。
 
    挖掘这个 $\uparrow$ 放在什么位置才是合法的。发现，这个向上一定是 $\rightarrow \uparrow\rightarrow $ 的情况，并且不能放在第一个 $\downarrow$ 的前面和最后一个 $\downarrow$ 的后面。
 
    考虑这样组合：放好 $\downarrow$，放 $\rightarrow \uparrow\rightarrow$（同时保证其不在开头和结尾），放 $\rightarrow$。
 
    总共有 $H-1+1=H$ 个 $\downarrow$，所以除掉开头结尾有 $H-1$ 个位置，放 $\rightarrow \uparrow\rightarrow$ 就有 $H-1$ 种方案。

    然后再插 $W-1-2=W-3$ 个 $\rightarrow$，根据多重集的组合数有 $\binom{H+1+W-3}{W-3}=\binom{H+W-2}{W-3}$ 种方案。
 
    因此对于上，总方案数就是
 
    $$
    (H-1)\times \binom{H+W-2}{W-3}
    $$
 
    对于左同理计算即可。
 
代码：

```cpp
#include <iostream>
#include <cstring>
#include <algorithm>

using namespace std;

typedef long long ll;
const int mod=998244353;
inline int Mod(int x) { return x<0 ? x+mod : (x>=mod ? x-mod : x); }
inline void adm(int &x,int y) { x=Mod(x+y); }
inline int qmi(ll a,int b)
{
	ll res=1;
	while (b)
	{
		if (b&1) res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}

const int N=400000;
int fac[N+10],infac[N+10];
inline int binom(int a,int b) 
{ 
	if (a<0 || b<0 || a<b) return 0;
	return (ll)fac[a]*infac[b]%mod*infac[a-b]%mod; 
}

int main()
{
	fac[0]=1;
	for (int i=1;i<=N;i++) fac[i]=(ll)fac[i-1]*i%mod;
	infac[N]=qmi(fac[N],mod-2);
	for (int i=N-1;i>=0;i--) infac[i]=(ll)infac[i+1]*(i+1)%mod;
	
	int T;
	cin >> T;
	while (T--)
	{
		int h,w,k;
		cin >> h >> w >> k;
		int t=(2ll*h*w-h-w-(h+w-2))%mod;
		if (k<h+w-2) cout << "0\n";
		else if (k==h+w-2) cout << binom(h+w-2,h-1) << "\n";
		else if (k==h+w-1) cout << 1ll*binom(h+w-2,h-1)*t%mod << "\n";
		else 
		{
			int u=1ll*binom(h+w-2,h-1)*t%mod*Mod(t-1)%mod*infac[2]%mod;
			int s=1ll*binom(h+w-4,h-2)*(h+w-3)%mod;
			
			int up=1ll*(h-1)*binom(h+w-2,w-3)%mod;
			int lft=1ll*(w-1)*binom(h+w-2,h-3)%mod;
			
			int ans=((ll)Mod(u-s)+up+lft)%mod;
			cout << ans << "\n";
		}
	}
	
	return 0;
}
```

---

### 题解 3：题解：AT_arc203_c [ARC203C] Destruction of Walls

- 作者：Eddie08012026（UID 958228）
- 发布时间：2025-12-11 16:46
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/crw52ga1

## 分析

首先发现 $0 \leq K \leq H+W$，考虑分类讨论。

总墙数 $p=(h-1)w+(w-1)h$，从左上角走到右下角至少的步数 $f=h+w-2$。

- $K<H+W-2$，无解。
  
- $K=H+W-2$，即为从左上角 $(1,1)$ 走到右下角 $(h,w)$ 的方案数，从 $f$ 步中选出 $h-1$ 步往下走，答案为 $\binom{h+w-2}{h-1}$。
  
- $K=H+W-1$，即为从左上角 $(1,1)$ 走到右下角 $(h,w)$ 的路径的基础上再拆一堵墙，总墙数 $p=(h-1)w+(w-1)h$，方案数为 $\binom{h+w-2}{h-1}\times (p-f)$。

- $K=H+W$，此时又有两种情况：

  - 路径长度为 $h+w-2$。此时可能会重复算一种情况，就是开放了一个二乘二方格中的所有墙，此时有两种走法，因此会将答案多算 $1$，考虑如何处理。
 
    假设这个二乘二方格的左上端点为 $(i,j)$，多算的方案数即为从 $(1,1)\rarr(i,j)$ 的方案数乘 $(i+1,j+1)\rarr(h,w)$ 的方案数。总多算方案数为 $\sum_{i=1}^{h-1}\sum_{j=1}^{w-1} \binom{i+j-2}{i-1}\binom{h+w-i-j-2}{h-i-1}$。
 
    那么这里我给出代数推导：（其中第一步先化简内层，将 $i$ 当作常量，发现上指标相加不变，使用上指标卷积 $\sum_{i=0}^{h}\binom{i}{a}\binom{h-i}{b} = \binom{h+1}{a+b+1}$ 可以先消掉一维。）
 
    $\sum_{i=1}^{h-1}\sum_{j=1}^{m-1} \binom{i+j-2}{i-1}\binom{h+w-i-j-2}{h-i-1}=\sum_{i=1}^{h-1}\binom{i+j-2}{i-1}\binom{h+w-3}{h-1}=\binom{h+w-3}{h-1}\times(h-1)$

  - 路径长度为 $h+w$，此时没有多余的步数，这种情况出现在向上走了一步后面再向下走了一步或向左走了一步后面再向右走了一步，若向上走了一步，那么在竖直方向上的总步数是 $h+1$，而在水平方向上的总步数依然是 $w−1$。发现，如果有一步是向上的，那么它的上一步和下一步都必须是向右的，那么我们将右上右绑定在一起当作向下走，最后乘以在向下走的步数中选取一步右上右的方案数（这一步不能出现在第一步或最后一步），有方案数 $\binom{h+w-2}{h+1}\times(h-1)$。向左走一步同理。
 
  这种方案的方案数为：

  $$\binom{h+w-2}{h-1}\binom{p-f}{2}-\binom{h+w-3}{h-1}\times(h-1)+\binom{h+w-2}{h+1}\times(h-1)+\binom{h+w-2}{w+1}\times(w-1)$$

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int t,n,m,k,jie[400005],inv[400005];
const int mod=998244353;
int qpow(int x,int y){
	int ans=1;
	while(y){
		if(y&1)ans=1ll*ans*x%mod;
		x=1ll*x*x%mod;
		y>>=1;
	}
	return ans;
}
long long C(int x,int y){
	if(x==0||y==0)return 1; 
	if(x==y)return 1;
	return 1ll*jie[x]*inv[x-y]%mod*inv[y]%mod;
} 
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>t;
	jie[0]=1;
	for(int i=1;i<=400000;i++){
		jie[i]=1ll*jie[i-1]*i%mod;
		inv[i]=qpow(jie[i],mod-2);
	}
	while(t--){
		cin>>n>>m>>k;
		int len=n+m-2;
		int ge=(1ll*(n-1)*m+1ll*(m-1)*n)%mod;
		if(k<len){
			cout<<"0\n";
			continue;
		}if(k==len){
			cout<<C(len,n-1)<<'\n';
			continue;
		}if(k==len+1){
			cout<<1ll*C(len,n-1)*(ge-len+mod)%mod<<"\n";
			continue;
		}
		cout<<(1ll*C(len,n-1)*(ge-len+mod)%mod*(ge-len-1+mod)%mod*inv[2]%mod-1ll*C(n+m-3,n-1)*(n-1)%mod+1ll*C(n+m-2,n+1)*(n-1)%mod+1ll*C(n+m-2,m+1)*(m-1)%mod+(long long)mod)%mod<<"\n"; 
	}
	return 0;
}

```

---

### 题解 4：题解：AT_arc203_c [ARC203C] Destruction of Walls

- 作者：EricWan（UID 377873）
- 发布时间：2025-08-04 09:59
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kznl6uvq

闲话：很 ARC 风味的一场 ARC，AB 水分讨，C 是一个人工容斥题，感觉还比较 interesting，然而我不会计数做了一个半小时，最后没时间看 D 了，赛后觉得 D 也不难（？）（一个暴力 ODT 维护（？），边界太多不想写）。

---

正题。

题意，给一个网格图，格与格之间有墙，拆出给定数量的墙要求左上角和右下角联通，问方案数。

下令 $n=H$ 与 $m=W$，更适合中国宝宝，另外 $k=K$。将格子删墙改为点阵连线，更适合中国宝宝。

### 情况一 $k<n+m-2$

可以证明，无合法方案，因为走到右下角至少需要经过 $n+m-2$ 条边。

### 情况二 $k=n+m-2$

这是后面两个情况的基石，可以发现，$k=n+m-2$ 时原题等价与格路计数，向右走 $m-1$ 步，向下走 $n-1$ 步，答案为 $\binom{n+m-2}{m-1}$。

### 情况三 $k=n+m-1$

可以发现，随便开通一条路再瞎放一条边答案是对的，不重不漏，答案为 $\binom{n+m-2}{m-1}\times(2\times n\times m-2\times n-2\times m+2)$。

### 情况四 $k=n+m$

可以发现，如果按照上面的方法，先开通一条路再随便放两个边，答案为 $\binom{n+m-2}{m-1}\times\binom{2\times n\times m-2\times n-2\times m+2}2$，这样既会算重也会算漏。

为什么会算重？考虑有一个“方块”的情况。

```
+--+  +  +
   |
+  +--+  +
   |  |
+  +--+  +
      |
+  +  +--+
```

类似这样的路，就会被两个原路的方案统计，考虑斥掉一倍。想要计算这样的路的个数，我们把一个“方块”想象为一种转移，因此我们只需要统计“$n-2$ 个向下转移”加“$m-2$ 个向右转移”加“$1$ 个方块转移”的排列方案数。容易计算出这个问题的答案为 $\binom{n+m-4}{m-2}\times(n+m-3)$，意思是先排“$n-2$ 个向下转移”加“$m-2$ 个向右转移”，最后找一个空放“$1$ 个方块转移”。

为什么会算漏？因为我们还会少算一些方案，类似下面的。

```
+  +--+  +  +
|  |  |
+--+  +--+--+
```

这些路都会在一个时刻返祖一下，然后正常走。容易发现，这些路都有下面两个结构之一：

```
+  +--+
   |
+--+  +

+  +
   |
+--+
|
+  +
```

我们盯着上面这种结构看，发现最终路径由 $n$ 个向下转移、一个这个结构、$m-3$ 个向右转移组成，且最后的转移方案序列必须在这个结构被执行的位置前后有至少一个向下转移（否则会跑出地图上下界）。最后这一步的计算答案式子可以看代码。

```cpp
int n, m, k;
mint fac[10000005], inv[10000005];
#define C(a, b) C(a, b, fac, inv)
mint solve(int x, int y) {
	// x 个 A，y 个 B，1 个 C，求 C 在 A 中间的方案数
	// 还是容斥，全方案减“把 C 看成 A 然后把 C 放在两头”的方案
	return C(x + y + 1, x) * (y + 1) - C(x + y + 1, x + 1) * 2;
}
signed main() {
	build_factorial(10000000, fac, inv);
	multiple_cases(T) {
		cin >> n >> m >> k;
		if (k < n + m - 2) {
			cout << 0 << endl;
		} else if (k == n + m - 2) {
			cout << C(n + m - 2, m - 1) << endl;
		} else if (k == n + m - 1) {
			cout << C(n + m - 2, m - 1) * (2 * n * m - 2 * n - 2 * m + 2) << endl;
		} else {
			mint ans = C(n + m - 2, m - 1) * (2 * n * m - n - m - k + 2) * (2 * n * m - n - m - k + 1) / 2;
			ans -= C(n + m - 4, n - 2) * (n + m - 3);
			if (m >= 3) ans += solve(n, m - 3);
			if (n >= 3) ans += solve(m, n - 3);
			cout << ans << endl;
		}
	}
	return 0;
}
```

---

### 题解 5：AT_ARC203_C の题解

- 作者：aaron0919（UID 818165）
- 发布时间：2025-08-04 21:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/t2opwuaj

### AT_ARC203_C の题解

因为是从博客上扣的，所以格式怪怪的，[博客访问更佳！！！](https://aaron20100919.github.io/display/summary/arc.html)

赛时死活想不到为什么会有路径长为 $H+W$ 的，根本想不到，以下用 $n,m$ 代替 $H,W$。

官方题解讲的似乎不是很清楚，我主要补充。

最简单的部分就不赘述了。

$$
ans = \begin{cases}
0 & \text{if } k < n + m - 2 \\
\binom{n + m - 2}{n - 1} & \text{if } k = n + m - 2 \\
\binom{n + m - 2}{n - 1} \cdot \binom{n(m - 1) + m(n - 1) - (n + m - 2)}{1} & \text{if } k = n + m - 1 \\
??? & \text{if } k = n + m
\end{cases}
$$

考虑 $???$ 应该是什么。

先统计路径长为 $n+m-2$ 的方案数，也就是 $k=m+n-1$ 是再多选一条边，也就是 $\binom{n + m - 2}{n - 1} \cdot \binom{n(m - 1) + m(n - 1) - (n + m - 2)}{2}$。

但是可能会有重复的，考虑是什么情况。

~~根本画不出图，被我咕掉了。~~

就是会把 $2\times2$ 的小矩阵打穿，这样就有两条路，但是两条路都会算一遍，要减掉。

所以应该减去所有打穿小矩阵的方案数 $\binom{n+m-4}{n-2}\cdot(n+m-3)$。

啊，不管了，下面的才是重点。

---

还差路径长度为 $n+m$ 的情况，就是多一个 $\leftrightarrows$ 或 $\uparrow\downarrow$ 的情况。

这又应该怎么算，考虑看成一个最短路再多折回一次。

举个多一个 $\uparrow\downarrow$ 的情况的例子：

| $\downarrow$  |               |               |               |              |
| :-----------: | :-----------: | :-----------: | :-----------: | :----------: |
| $\rightarrow$ | $\rightarrow$ | $\rightarrow$ | $\rightarrow$ | $\downarrow$ |
|               |               |               |               |   $(n,m)$    |

多加两行。

| $\downarrow$  |               |                    |                    |              |
| :-----------: | :-----------: | :----------------: | :----------------: | :----------: |
| $\rightarrow$ | $\downarrow$  |                    |                    |              |
|               | $\rightarrow$ | $\blue\rightarrow$ | $\blue\downarrow$  |              |
|               |               |                    | $\blue\rightarrow$ | $\downarrow$ |
|               |               |                    |                    |  $(n+2,m)$   |

把其中一个 $\downarrow$ 翻成 $\uparrow$ 就得到了 $\uparrow\downarrow$ 的情况。

| $\downarrow$  |               |                   |                   |              |
| :-----------: | :-----------: | :---------------: | :---------------: | :----------: |
| $\rightarrow$ | $\downarrow$  |                   | $\red\rightarrow$ | $\downarrow$ |
|               | $\rightarrow$ | $\red\rightarrow$ |  $\red\uparrow$   |   $(n,m)$    |

注意翻转时（蓝到红）$\downarrow$ 的前后必须都是 $\rightarrow$，把它们捆到一起来计算。

这个部分等价于官方题解讲得不明不白的地方，同时也解释了第一个和最后一个 $\downarrow$ 为什么不能翻转：

:::info[官方题解]
> Consider the case where this direction is vertical. When the shortest path length is $H+W$, the movements before and after this move must be horizontal. If we replace these H-V-H movements with V', we can see that this corresponds to arranging $H+1$ V and $W-3$ H movements, then replacing one of the $2$-nd to $H$-th V movements with V'.
:::

多一个 $\leftrightarrows$ 的答案是类似的，拼起来就是 $(n-1) \cdot \binom{n+m-2}{m-3} + (m-1) \cdot \binom{n+m-2}{n-3}$。

把他们都拼起来，就能召唤 AC 了！

:::info[完全体]
$$
ans = \begin{cases}
0 & \text{if } k < n + m - 2 \\
\binom{n + m - 2}{n - 1} & \text{if } k = n + m - 2 \\
\binom{n + m - 2}{n - 1} \cdot \binom{n(m - 1) + m(n - 1) - (n + m - 2)}{1} & \text{if } k = n + m - 1 \\
\binom{n + m - 2}{n - 1} \cdot \binom{n(m - 1) + m(n - 1) - (n + m - 2)}{2}-\binom{n+m-4}{n-2}\cdot(n+m-3)+ (n-1) \cdot \binom{n+m-2}{m-3} + (m-1) \cdot \binom{n+m-2}{n-3}& \text{if } k = n + m \\
\end{cases}
$$

[代码自取。](https://atcoder.jp/contests/arc203/submissions/68218962)
:::

---

### 题解 6：ARC203C

- 作者：yinpeichu2021（UID 557463）
- 发布时间：2025-08-06 10:44
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/j0x6r4pl

我们可以将题意转化为：$n\times m$ 的网格图，求选出 $K$ 条边的方案数满足只通过这些边可从左上到达右下。也就是将一个房间看作一个点，墙看作连接两点的边。

## Sol

$K<n+m-2$ 时显然为 $0$。接下来分别求 $K=n+m-2,n+m-1,n+m$ 的答案。令 $t=n\times(m-1)+m\times(n-1)-(n+m-2)$ 也就是除去一条最短路径后剩下的边数。

$K=n+m-2$ 时，答案就是最短路径的数量，设其为 $S(n,m)=\dbinom{n+m-2}{n-1}$。

$K=n+m-1$ 时，答案就是选择一个最短路径，再从剩下的边中选出一个，即 $S(n,m)\times t$。

$K=n+m$ 时，我们发现有两类情况，第一类是先选择一个最短路径，再选择两条边，另一类是包含恰好一条向左/向上的边的完整的路径。

首先先考虑第一类。答案先是 $S(n,m)\times\dbinom{t}{2}$，但是我们发现某一个拐角处会记重，考虑去掉这个重复情况。我们可以发现这个拐角一定形如 $\boxed{\begin{matrix}\texttt{xa.}\\\texttt{byp}\\\texttt{.q?}\end{matrix}}$，其中记重的是 $\texttt{xay}\dots$ 和 $\texttt{xby}\dots$，可以发现把 $\texttt{y}\dots$ 向左上平移到 $\texttt{x}$ 处，也就是转化成了 $S(n-1,m-1)$ 种路径，我们可以发现对于这条路径上的每一个点进行逆操作都会唯一对应一个合法的重复路径，所以这重复的情况答案就是 $S(n-1,m-1)\times(n-1+m-1-1)$。

然后考虑第二类，形如 $\begin{matrix}\texttt{.}\color{red}\texttt{x}\\\texttt{xx}\\\texttt{x.}\\\texttt{x}\color{red}\texttt{x}\end{matrix}$，$\begin{matrix}{\color{red}\texttt{x}}\texttt{x}\\\texttt{.x}\\\texttt{xx}\\{\color{red}\texttt{x}}\texttt{.}\end{matrix}$，$\begin{matrix}\texttt{.xxx}\\{\color{red}\texttt{x}}\texttt{x.}{\color{red}\texttt{x}}\end{matrix}$ 或 $\begin{matrix}{\color{red}\texttt{x}}\texttt{.x}{\color{red}\texttt{x}}\\\texttt{xxx.}\end{matrix}$，其中 $\texttt{x}$ 表示路径，标红的表示这一部分路径的起终点。容易发现出现了 1 或 3 就一定会出现 2 或 4，所以只需要计算前两种的答案；我们又发现 1 和 3 将 $n,m$ 互换是对称的，所以只需考虑第一种（注意这里意思不是只要算第一种的答案，而是将第一种的答案式子中 $n,m$ 交换就是第三种的答案）。我们可以与第一类情况一样分析，将终点平移到与起点重合，令起终点之间行坐标的差为 $l+1(1\le l<n)$，则路径数为 $S(n-l-1,m)$，如上分析答案即为 $S(n-l-1,m)\times(n-l-1+m-1)$。但是我们发现如果形如 $\begin{matrix}\texttt{.|}{\color{red}\texttt{x}}\\\texttt{x|x}\\\texttt{x|.}\\\texttt{x|}\color{red}\texttt{x}\end{matrix}$ 也就是恰好在边界处时会多算不合法的答案，要去掉这个答案。重复的种类数应为 $\sum\limits_{j=l+2}^n S(n-j+1,m)$，其中 $j$ 枚举的是终点的行坐标，化简过程如下：$\sum\limits_{j=l+2}^n \dbinom{n-j+1+m-2}{m-1}=\sum\limits_{j=0}^{n-l-2} \dbinom{j+m-1}{m-1}=\dbinom{n-l-1+m-1}{m}=\dbinom{n+m-2-l}{m}$。所以总答案化简过程如下：

$$
\begin{align}
Ans&=\sum_{l=1}^{n-1}\dbinom{n+m-3-l}{m-1}(n+m-2-l)-\dbinom{n+m-2-l}{m}\\
&=\sum_{l=1}^{n-1}m\dbinom{n+m-2-l}{m}-\sum_{l=1}^{n-1}\dbinom{n+m-2-l}{m}\\
&=(m-1)\sum_{l=1}^{n-1}\dbinom{m-2+l}{m}\\
&=(m-1)\dbinom{m-2+n-1+1}{m+1}\\
&=(m-1)\dbinom{n+m-2}{m+1}\\
\end{align}
$$

其中 $(2)\to(3)$ 时同时也将 $l\gets n-l$。化简过程中利用到了 $\sum\limits_{k=0}^m\binom{n+k}{n}=\binom{n+m+1}{n+1}$ 也就是杨辉三角同一列之和的公式。

## Code

```cpp
#include<bits/stdc++.h>
#define eps 1e-6
#define MOD 998244353
#define inf 0x3f3f3f3f
#define INF 0x3f3f3f3f3f3f3f3f
using namespace std;
mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
typedef long long LL;
typedef long double LD;
typedef unsigned long long ULL;
typedef pair<int,int> pii;
#define fi first
#define se second
#define MAXN 300005
namespace Comb{
	vector<LL>fc,fci;
	LL ksm(LL a,int b,int mod=MOD){
		LL res=1;
		while(b){
			if(b&1)res=res*a%mod;
			a=a*a%mod,b/=2;
		}
		return res;
	}
	void Init(int N){
		fc.resize(N+1),fci.resize(N+1);
		fc[0]=1;for(int i=1;i<=N;i++)fc[i]=fc[i-1]*i%MOD;
		fci[N]=ksm(fc[N],MOD-2);
		for(int i=N-1;i>=0;i--)fci[i]=fci[i+1]*(i+1)%MOD;
	}
	LL C(int n,int m){
		if(n<m||n<0||m<0)return 0;
		return fc[n]*fci[m]%MOD*fci[n-m]%MOD;
	}
}using namespace Comb;
const LL inv2=ksm(2,MOD-2);
int n,m,k;
LL C2(LL a){a%=MOD;return a*(a-1)%MOD*inv2%MOD;}
LL S(int n,int m){return C(n+m-2,n-1);}
void solve(){
	cin>>n>>m>>k;
	LL t=1ll*n*(m-1)+1ll*m*(n-1)-(n+m-2);
	if(k<n+m-2)puts("0");
	else if(k==n+m-2)cout<<C(n+m-2,n-1)<<'\n';
	else if(k==n+m-1)cout<<C(n+m-2,n-1)*(t%MOD)%MOD<<'\n';
	else if(k==n+m){
		LL s=C(n+m-2,n-1)*C2(t)%MOD;//第一类
		s=(s-S(n-1,m-1)*(n+m-3)%MOD+MOD)%MOD;//减去第一类的重复答案
		s=(s+C(n+m-2,m+1)*(m-1)%MOD)%MOD;//第二类1.
		s=(s+C(n+m-2,n+1)*(n-1)%MOD)%MOD;//第二类3.
		cout<<s<<'\n';
	}
}
signed main(){
	Init(500000);
	int T;cin>>T;
	while(T--)solve();
	return 0;
}
```

---

### 题解 7：AT_arc203_c

- 作者：zjc5（UID 671258）
- 发布时间：2025-08-04 12:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/61ewl61g

从左上角移动到右下角至少需要拆 $n+m-2$ 面墙，因此 $k\lt n+m-2$ 时方案数为 $0$。

设 $P(n,m)$ 为从一个 $n$ 行 $m$ 列的网格的左上角到右下角的路径数，显然有 $P(n,m)={n+m-2\choose n-1}$。

## $k=n+m-2$

答案为 $P(n,m)$。

## $k=n+m-1$

打通一条路径后再拆除一面墙，答案为 $P(n,m)\times(2nm-2n-2m+2)$。

## $k=n+m$

考虑式子 $\sum\limits_{i=1}^{n}\sum\limits_{j=1}^{m}P(i,j)P(n+1-i,m+1-j)$，它表示将 $n$ 行 $m$ 列的网格上的路径分成两段的方案数，因此等价与 $(n+m-1)P(n,m)$。

1. 打通一条路径后再拆除两面墙。

共有 $P(n,m)\times{2nm-2n-2m+2\choose2}$ 种方案。

发现情况 $\begin{matrix}\texttt{**..}\\\texttt{.**.}\\\texttt{.**.}\\\texttt{..**}\end{matrix}$（$*$ 表示打通的格子）会被统计两次。

设 $2\times2$ 都被打通的格子的左上角为 $(a,b)$。

那么方案数为：

$$\sum_{a=1}^{n-1}\sum_{b=1}^{m-1}P(a,b)P(n-a,m-b)\\=(n+m-3)P(n-1,m-1)$$

2. 打通一条长为 $h+w-1$ 的路径。

例如 $\begin{matrix}\texttt{**.}\\\texttt{.*.}\\\texttt{**.}\\\texttt{*..}\\\texttt{***}\end{matrix}$，发现此类路径一定会恰好包含两个 $\begin{matrix}\texttt{**}\\\texttt{.*}\\\texttt{**}\end{matrix}$ 类的图形。

讨论开口向左的情况，设这个图形左上角为 $(a,b)$，共 $l$ 行，共有方案：

$$\sum_{a=1}^{n-l}\sum_{b=1}^{m-1}P(a,b)P(n-l+1-a,m+1-b)\\=(n+m-l-1)P(n-l,m)-{n+m-l-1\choose m}$$

开口向右，上，下的情况同理，因此总方案数为：

$$\frac{1}{2}\Big(\sum_{l=2}^{n-1}2(n+m-l-1)P(n-l,m)-2{n+m-l-1\choose m}+\sum_{l=2}^{m-1}2(n+m-l-1)P(m-l,n)-2{n+m-l-1\choose n}\Big)\\=\sum_{l=2}^{n-1}m{n+m-l-1\choose m}-{n+m-l-1\choose m}+\sum_{l=2}^{m-1}n{n+m-l-1\choose n}-{n+m-l-1\choose n}\\=(m-1){n+m-2\choose m+1}+(n-1){n+m-2\choose n+1}$$

预处理组合数，每次询问时间复杂度 $O(1)$。

[AC 记录](https://atcoder.jp/contests/arc203/submissions/68212321)

---

### 题解 8：AT_arc203_c

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-07-01 11:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xwarulo2

前置要求：脑子。
## 做法
从 $(1,1)$ 到 $(n,m)$ 至少花 $n+m-2$ 步。观察到 $k\le n+m$ 开始分讨。

对于 $k<n+m-2$，无解。

对于 $k=n+m-2$，问的就是最优路径方案数 $\binom{n+m-2}{n-1}$。

对于 $k=n+m-1$，多拆一堵墙不会影响什么，直接在剩余的墙中选一个即可 $\binom{n+m-2}{n-1}\times\binom{2(n-1)(m-1)}{1}$。

---
对于 $k=n+m$。

分两大类，第一种是从 $(1,1)$ 到 $(n,m)$ 路径长度为 $n+m-2$；另一个是长度为 $n+m$。

---

对于 $n+m-2$，相当于另外两个墙是额外选的。然后直接用 $\binom{n+m-2}{n-1}\times\binom{2(n-1)(m-1)}{2}$ 来计算，会出现重复的情况。

考虑对于如图。

![](https://cdn.luogu.com.cn/upload/image_hosting/1ricvx8e.png)

删除蓝色四堵墙是一种情况，但被红色和绿色两种不同的最优路径计算了。考虑计算有多少个这种可能情况。


![](https://cdn.luogu.com.cn/upload/image_hosting/w2a5k4dh.png)

令绿色点为 $(x,y)$，则从起点到绿色连的路径数为 $\binom{x+y-2}{x-1}$，从红色点到终点的路径数为 $\binom{(n-x)+(m-y)-2}{(n-x)-1}$。根据乘法原理，$\binom{x+y-2}{x-1}\times\binom{(n-x)+(m-y)-2}{(n-x)-1}$ 种不重复的穿过删除方案，而我们每种都多算了一次，减去即可。因为小矩形内边都删的情况我们统计了两边。

对于一个 $(x,y)$，如果 $x<n$ 且 $y<m$，那么它就可以形成一个重复计算的小矩形。将有的小矩形多计算的减去就是答案。

对于路径长度为 $n+m-2$ 的情况，它的方案数为。
>$$
>\binom{n+m-2}{n-1}\times\binom{2(n-1)(m-1)}{2}-\sum_{x=1}^{n-1}\sum_{y=1}^{m-1}\binom{x+y-2}{x-1}\times\binom{(n-x)+(m-y)-2}{(n-x)-1}
>$$

对于 $\sum_{x=1}^{n-1}\sum_{y=1}^{m-1}\binom{x+y-2}{x-1}\times\binom{(n-x)+(m-y)-2}{(n-x)-1}$，考虑化简。

::::info[数学化简]
令。
$$
i=x-1,\quad j=y-1,\quad a=n-2,\quad b=m-2
$$
当 $n,m\ge 2$ 时，原式化为。
$$
S=\sum_{i=0}^{a}\sum_{j=0}^{b}
\binom{i+j}{i}\binom{a+b-i-j}{a-i}
$$
固定 $k=i+j$，由范德蒙德卷积。
$$
\sum_{i}\binom{k}{i}\binom{a+b-k}{a-i}
=\binom{a+b}{a}
$$
而 $k=0,1,\dots,a+b$，共有 $a+b+1$ 项，因此。
$$
S=(a+b+1)\binom{a+b}{a}
$$
代回 $a=n-2,\ b=m-2$，得。
$$
S=(n+m-3)\binom{n+m-4}{n-2}
$$

::::

::::info[组合意义化简]

两者组合数相乘，可以认为是从 $(1,1)$ 到 $(x,y)$ 后再从 $(x+1,y+1)$ 到 $(n,m)$ 的方案数。

等价于 $(1,1)$ 到 $(n-1,m-1)$。而这个路径上有 $(n-1)+(m-1)-1=n+m-3$ 个格点。

每个格点都可能是一个在原图上的一对 $(x,y)(x+1,y+1)$，都有 $(1,1)$ 到 $(n-1,m-1)$ 种方案数，即 $\binom{n+m-4}{n-2}$。

所以总共就是 $(n+m-3)\binom{n+m-4}{n-2}$。

::::

总之，可以化简得到.
$$
\sum_{x=1}^{n-1}\sum_{y=1}^{m-1}\binom{x+y-2}{x-1}\times\binom{(n-x)+(m-y)-2}{(n-x)-1}=(n+m-3)\binom{n+m-4}{n-2}
$$

综上，路径长度为 $n+m-2$ 的方案数为。


>$$
>\binom{n+m-2}{n-1}\times\binom{2(n-1)(m-1)}{2}-(n+m-3)\binom{n+m-4}{n-2}
>$$

---

对于路径长度为 $n+m$，一定走了一次回头路。在竖直或水平方向上多分配了两步。

假设在竖直方向上多分配了两步，那么相当于是竖直走了 $n+1$ 步，水平走了 $m-1$ 步。按照竖直移动和水平移动分类，那么不考虑同类内部的情况下方案数为 $\binom{n+m}{n+1}$。

发现对于一步向上走，它前一步和后一步一定是水平方向移动。所以将这两个强制要求的步数去掉，那么方案数就是 $\binom{n+m-2}{n+1}$。现在考虑那个向上走的是哪一步，然后我们去掉的两个水平的直接可以补在它的前后。注意到第一步和最后一步竖直移动不能是向上操作，其它的都可以向上操作。从中选出一个即可。

所以方案数为 $\binom{n+m-2}{n+1}\binom{n-1}{1}$。对于水平方向多走的情况，同理可得为 $\binom{n+m-2}{m+1}\binom{m-1}{1}$。


综上，路径长度为 $n+m-2$ 的方案数为。
>$$
>\binom{n+m-2}{n+1}\binom{n-1}{1}+\binom{n+m-2}{m+1}\binom{m-1}{1}
>$$

---

所以答案就是。

$$
\binom{n+m-2}{n-1}\times\binom{2(n-1)(m-1)}{2}-(n+m-3)\binom{n+m-4}{n-2}+\binom{n+m-2}{n+1}\binom{n-1}{1}+\binom{n+m-2}{m+1}\binom{m-1}{1}
$$

实现即可。
## 代码
::::success[Accepted code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
const int N=5e5+10;
int mypow(int a,int k)
{
	a%=mod;
	if(k==0)return 1;
	int res=a;k--;
	while(k)
	{
		if(k&1)res=(res*a)%mod;
		a=(a*a)%mod;
		k>>=1;
	}
	return res;
}
int jc[N];
int C(int n,int m)
{
	if(n<m)return 0;
	return (jc[n]*mypow((jc[m]*jc[n-m])%mod,mod-2))%mod;
}
int f(int x,int y)//从 (1,1) 到 (x,y) 的方案数 
{
	x--,y--;
	int xx=x+y,yy=y;
	return C(xx,yy);
}
int n,m,k;
void solve()
{
	cin>>n>>m>>k;
	if(k<n+m-2)
	{
		cout<<"0\n";
		return ;
	}
	else if(k==n+m-2)
	{
		cout<<f(n,m)<<"\n";
		return ;
	}
	else if(k==n+m-1) 
	{
		int p=(n-1)*m+(m-1)*n;p%=mod;
		p-=n+m-2;
		p%=mod;p=(p+mod)%mod;
		int res=f(n,m)*p;
		cout<<res%mod<<"\n";
		return ;
	}
	else
	{
		int A=C(n+m-2,n-1)%mod*(2*(n-1)*(m-1)%mod);A%=mod;
		A=A*((2*(n-1)*(m-1)-1)%mod)%mod;
		A=(A*mypow(2,mod-2))%mod;
		int B=C(n+m-4,n-2)*(n+m-3)%mod;
		A-=B;A%=mod;A=(A+mod)%mod;
		int D=C(n+m-2,n+1)*(n-1)%mod;
		int E=C(n+m-2,m+1)*(m-1)%mod;
		cout<<(A+D+E)%mod<<"\n";
		return ;
	}
}
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    jc[0]=1;for(int i=1;i<N;i++)jc[i]=(jc[i-1]*i)%mod;
    int T;cin>>T;
    while(T--)solve();
    return 0;
}
```
::::

---

### 题解 9：题解：AT_arc203_c [ARC203C] Destruction of Walls

- 作者：Austin0116（UID 760134）
- 发布时间：2025-12-11 21:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tzl7mgsp

# 分析
容易注意到 $k \le n+m$ 的性质，直接分讨。
> $k=n+m-2$

每一步都可以往右走以及往下走，一共有 $n+m-2$ 步，所以方案数就是

$$\dbinom{n+m-2}{n-1}$$
> $k=n+m-1$

前 $n+m-1$ 步与上面类似，最后 $1$ 步随便选，所以此时方案数为 
$$\dbinom{n+m-2}{n-1}(n(m-1)+m(n-1)-n-m+2)$$

> $k=n+m-2$

最恶心的一个部分。

首先我们要考虑步数为 $n+m-2$ 的情况，如果直接像上一种情况分讨的话，就会多算一点。因为对于每一条路线，它的横可能下来一格，竖可能往左来一格，所以我们要减去这种情况，我们直接枚举这些情况的点，这些情况的方案数就是：

$$ \sum_{i=1}^{n-1}\sum_{j=1}^{m-1}\dbinom{i+j-2}{i-1}\dbinom{n+m-2-i-j}{n-i-1} $$

这个公式的意思就是由 $(1,1)$ 到 $(i,j)$ 再到 $(i+1,j+1)$ 最后到 $(n,m)$ 的方案数。

上指标卷积一下就可以得到：
$$
\dbinom{n+m-3}{n-1}(n-1)
$$

接下来我们考虑步数为 $n+m$ 的情况，就是我们在某一个时候往回走了一步又回来走了一步，这里我们分讨一下向上走和向左走，向上走的方案数就是：
$$
\dbinom{n+m-2}{n-1}(n-1)
$$
向左走的情况类似。
# 代码
```cpp
#include <bits/stdc++.h>
#define p 998244353
#define N 400005
#define ll long long
using namespace std;
int T,n,m,k,fc[N],inv[N],sum;
__int128 tmp;
inline int qpow(int x,int y){
	int sum=1;
	while(y){
		if(y&1) sum=(ll)sum*x%p;
		x=(ll)x*x%p;
		y>>=1;
	}
	return sum;
}
inline ll C(int x,int y){
	if(y>x||y<0||x<0) return 0;
	if(!y||y==x) return 1;
	return (ll)fc[x]*inv[x-y]%p*inv[y]%p;
}
int main(){
	scanf("%d",&T);
	fc[0]=inv[0]=1;
	for(int i=1;i<N-2;i++){
		fc[i]=(ll)fc[i-1]*i%p;
		inv[i]=(ll)inv[i-1]*qpow(i,p-2)%p;
	}//预处理
	while(T--){
		scanf("%d%d%d",&n,&m,&k);
		if(k<n+m-2){
			puts("0");
			continue;
		}
		tmp=C(n+m-2,n-1);//分讨
		if(k==n+m-1) tmp=tmp*(2ll*n*m-2*n-2*m+2)%p;
		if(k==n+m){
			tmp=tmp*(2ll*n*m-2ll*n-2ll*m+2);
			tmp=((tmp*(2ll*n*m-2ll*n-2ll*m+1))>>1)%p;
			tmp=(tmp-C(n+m-3,n-1)*(n-1)%p+p)%p;//n+m-2步
			tmp=(tmp+C(n+m-2,n+1)*(n-1)%p+C(n+m-2,m+1)*(m-1)%p)%p; //n+m步
		}
		printf("%lld\n",(ll)tmp);
	}
	return 0;
} 
```

---

### 题解 10：题解：AT_arc203_c [ARC203C] Destruction of Walls

- 作者：WaterM（UID 943083）
- 发布时间：2025-08-26 20:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/woy47fnp

下面用 $n,m$ 代指 $H, W$。

不难注意到只有 $k \ge n+m-2$ 答案才不是 $0$。分情况讨论。

::::info[$k = n+m-2$]
这里一条从 $(1,1)\to (n,m)$ 的最短路径就与一种拆墙方案一一对应。考虑到最短路径等价于，向右走 $m-1$ 次和向下走 $n-1$ 次。

故答案为 $\binom{n+m-2}{n-1}$。

记：$g(n,m)$ 为，从 $(1,1)\to (n,m)$ 走最短路径的方案数，为 $\binom{n+m-2}{n-1}$。
::::
::::info[$k = n+m-1$]
在 $k=n+m-2$ 时，我们用最短路与答案一一对应。

此时多了一个墙可以拆。不难注意到上面的方案，对于每一种，拆掉其余任意一堵墙都会产生一种新的方案，并且不会算重。

记 $rem=n(m-1)+m(n-1)-(n+m-2)$ 为剩余的墙数量。随便拆掉一种，由分步的乘法原理，答案为 $g(n,m) \times rem$。
::::
:::::info[$k = n+m$]
仍然沿用上面的思路。这时要注意，答案不一定与最短路径一一对应。一种符合题意的走法，经过的墙的个数可能是 $n+m-2$ 也可能是 $n+m$。

::::info[经过 $n+m-2$ 堵墙]
仍是最短路径，可以在 $rem$ 堵没有拆过的墙内任选两个拆掉。先记答案 $ans=g(n,m) \times \binom{rem}{2}$。

当然，如果存在一个拐角，即 $(i,j)\to (i+1,j) \to (i+1,j+1)$ 的话，拆掉 $(i,j) \to (i,j+1)$ 和 $(i,j+1) \to (i+1,j+1)$ 的墙会算重。考虑一下这种拐角会被算几次，减掉就好。

也就是我们要计算 $t$ 为所有最短路径的拐角总数，然后 $ans \gets ans-\frac t 2$。

:::info[$t$ 的计算]
去枚举拐点是哪个。然后拐一下肯定要从 $(i,j)$ 走到 $(i+1,j+1)$，中间走过的点是 $(i+1,j)$ 或 $(i,j+1)$。

枚举完拐点，去考虑拐点向上走到 $(1,1)$，向下走到 $(n,m)$。

不难得到：
$$\frac t 2= \sum_{i=1}^n \sum_{j=1}^m g(i,j) \times g(n-i,m-j) $$
然后考虑快速求出这个式子。

大概就是，可以把 $(i,j)$ 和 $(i+1,j+1)$ 捏到一起。  
上面这个和式求的就是，一个 $(n-1,m-1)$ 的网格，所有经过 $(i,j)$ 的数量。

这里等价于所有路径数量，乘上路径长度（$n+m-3$）。  

就是，考虑每个点都会在每一条路径中算一下子。一条路径就会产生 $n+m-3$ 的贡献。

所以 $\frac t 2 = g(n-1, m-1) \times (n+m-3)$。
:::
::::

::::info[经过 $n+m$ 堵墙]
这个好搞。这里等价于，在某一次向下之后向左走一次（总共向右走 $m$ 次，向下走 $n-1$ 次，方案数 $g(n, m+1) \times (n-1)$），或者某一次向右之后向上走一次。

看看第一种情况。真的对吗？

就是，在向左走之前，一定要向右走一次。那仍然需要一个 $(i,j) \to (i,j+1) \to (i+1,j+1)$ 的拐点。和上面差不多思路，把 $(i,j)$ 和 $(i+1,j+1)$ 捏成一个点，仿照计算 $t$ 的思路去看看组合意义。这里钦定拐点之后**第一个横向移动是向左而不是向右**，保证不会算重。

故答案是 $(n-1)\times g(n-2, m+2) + (m-1) \times g(n+2,m-2)$。
::::
:::::

预处理阶乘，单次询问 $O(1)$，时间复杂度 $O(n+m+T)$。

---

### 题解 11：题解：AT_arc203_c [ARC203C] Destruction of Walls

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-07-02 20:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u0zo88uq

首先，将题目所有字母小写化。\
考虑分讨
- $k\le h+w-3$

显然无解

- $k=h+w-2$

此时下降一定有 $h-1$ 个，所以方案数为 $\binom{h+w-2}{h-1}$。

- $k=h+w-1$

发现此时一定是先生成一条合法路径，再随便 destroy 一堵墙，显然一定不重不漏。\
方案数 $\binom{h+w-2}{h-1}\times 2(hw-w-h+1)$

- $k=h+w$


通过观察发现可以分为两类

- 路径长度为 $h+w-2$

即随便再敲除两个。\
此时发现会算重，且算重只会发生在一个 $2\times2$ 的正方形中，可以右下和下右两种方式通过。\
所以可以得出重合的个数去掉即可。
$$\sum_{i=1}^{h-1}\sum_{j=1}^{w-1}\binom{i+j-2}{i-1}\binom{h+w-i-j-2}{h-i-1}$$
令 $s=i+j$，可以变为：
$$\sum_{s=2}^{h+w-2}\sum_{i=1}^{h-1}\binom{s-2}{i-1}\binom{h+w-s-2}{h-i-1}$$
变换一下：
$$\sum_{s=2}^{h+w-2}\sum_{i=0}^{h-2}\binom{s-2}{i}\binom{h+w-s-2}{h-2-i}$$
为范德蒙德卷积形式。
$$\sum_{s=2}^{h+w-2}\binom{h+w-4}{h-2}$$
发现里面与 $s$ 没有关系：
$$(h+w-3)\binom{h+w-4}{h-2}$$
那么这个类的答案就是：
$$\binom{h+w-2}{h-1}\binom{2(hw-w-h+1)}{2}-(h+w-3)\binom{h+w-4}{h-2}$$

- 路径长为 $h+w$

可以发现一定包含右上右或下左下，先讨论前者。\
路径需满足以下条件：\
$h$ 个下，$w-3$ 个的右，$1$ 个右上右。\
即为：$(w-2)\binom{h+w-2}{h}$。\
发现不合法情况即右上右出现在第一个下的前面，或者最后一个下的后面。\
假设右上右出现在第一个下前面，则第 $1$ 个下出现在第 $s+1$ 个位置。那么前 $s$ 个元素必定由 $1$ 个右上右和 $s-1$ 个右组成。\
剩下的 $h+w-s-3$ 个位置放剩余的 $h-1$ 个 下。则有不合法方案数：
$$\sum_{s=1}^{w-2} s\binom{h+w-s-3}{h-1} = \binom{h+w-2}{h+1}$$
前后等价，总共不合法方案数为：$2\binom{h+w-2}{h+1}$。\
下左下同理，所以方案数为：
$$(w-2)\binom{h+w-2}{h} - 2\binom{h+w-2}{h+1}+(h-2)\binom{h+w-2}{w} - 2\binom{h+w-2}{w+1}$$

总上所述：
$$ans = 
\begin{cases} 
0, & k \le h+w-3 \\[10pt]
\binom{h+w-2}{h-1}, & k = h+w-2 \\[10pt]
2(hw-h-w+1)\binom{h+w-2}{h-1}, & k = h+w-1 \\[10pt]
 \binom{h+w-2}{h-1}\binom{2(hw-h-w+1)}{2} - (h+w-3)\binom{h+w-4}{h-2} + (w-2)\binom{h+w-2}{h} - 2\binom{h+w-2}{h+1} + (h-2)\binom{h+w-2}{w} - 2\binom{h+w-2}{w+1}, & k = h+w 
\end{cases}$$
code:

```cpp
#include<bits/stdc++.h>
#define int long long
#define F(x,l,r) for(int x=(l);x<=(r);x++)
#define D(x,r,l) for(int x=(r);x>=(l);x--)
using namespace std;
const int N=4e5+100,mod=998244353;
int t,h,w,k;
int fac[N],inv[N];
int qpow(int x,int y){
	int res=1;
	while(y){
		if(y&1)res=res*x%mod;
		x=x*x%mod,y/=2;
	}
	return res;
}
int C(int n,int m){
	if(n<0||m<0||n<m)return 0;
	if(m==2)return n%mod*((n-1)%mod)%mod*499122177%mod;
	return fac[n]*inv[m]%mod*inv[n-m]%mod;
}
signed main(){
	fac[0]=1;
	F(i,1,N-1)fac[i]=fac[i-1]*i%mod;
	inv[N-1]=qpow(fac[N-1],mod-2);
	D(i,N-2,0)inv[i]=inv[i+1]*(i+1)%mod;
	scanf("%lld",&t);
	while(t--){
		scanf("%lld%lld%lld",&h,&w,&k);
		if(k==h+w)printf("%lld\n",(C(h+w-2,h-1)*C(2*(h*w-h-w+1),2)%mod-(h+w-3)*C(h+w-4,h-2)%mod+(w-2)*C(h+w-2,h)%mod-2*C(h+w-2,h+1)%mod+(h-2)*C(h+w-2,w)%mod-2*C(h+w-2,w+1)%mod+3*mod)%mod);
		if(k==h+w-1)printf("%lld\n",2*(h*w-w-h+1)%mod*C(h+w-2,h-1)%mod);
		if(k==h+w-2)printf("%lld\n",C(h+w-2,h-1));
		if(k<h+w-2)printf("0\n");
	}
}
```

---

### 题解 12：题解：AT_arc203_c [ARC203C] Destruction of Walls

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-08-06 15:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i38tbk4r

重要：$k\le h+w$。记 $r=(h(w-1)+w(h-1)-(h+w-2))$。

- $k<h+w-2$：答案是 $0$。

- $k=h+w-2$：答案是 $\binom{h+w-2}{h-1}$。

-  $k=h+w-1$：答案是 $\binom{h+w-2}{h-1}\times r$。即选择一条路径和不是路径上的一点。

- $k=h+w$。有两种路径长度。

  - 长度 $h+w-2$。$\binom{h+w-2}{h-1}\times \binom{r}{2}$ 只在有两条不同路径的时候会统计两遍。这个会在有 $2\times 2$ 被连接出现，那么压缩成 $1\times 1$，在转化为在这个路径上选择一个扩大。因此减去 $\binom{h+w-4}{h-2}\times (h+w-3)$。
  
  - 长度为 $h+w$。一定有一个竖着的往上走，两边都是横着的，或者一个横着的往左走，两边都是竖着的。现在只考虑第一种，第二种类似。考虑这个横竖横，整体折下去，变成一个往下的竖，再在这个里面选择一个不是边缘的竖变回去，相当于统计了答案。那么就是 $h+1$ 个竖，$w-3$ 个横。$\binom{h+w-1}{w-3}\times (h-1)$。

---

