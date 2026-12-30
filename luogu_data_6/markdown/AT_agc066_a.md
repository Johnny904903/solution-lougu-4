# AT_agc066_a [AGC066A] Adjacent Difference

- 难度：省选/NOI−（difficulty=6）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc066_a

## 题目描述

### 题目大意

给定一个大小为 $n\times n$ 的数组 $A$ 和数字 $d$，和数组中的每个数字 $A_{i,j}$，你可以对每个数字进行加上一个数或减去一个数的操作，使得每个数字与其相邻数字的差的绝对值大于等于 $d$。并且对于每个操作值的绝对值之和不超过 $\frac{1}{2}dn^2$。

## 输入格式

第一行输入两个数字 $n,d$。

接下来 $n$ 行，每行输入 $n$ 个数字，即输入数组 $A$。

## 输出格式

输出 $n$ 行，每行 $n$ 个数，表示更改后符合条件的数组。

## 样例

### 样例输入 #1

```text
3 5
-2 1 3
3 -4 -4
0 1 3
```

### 样例输出 #1

```text
-2 8 3
3 -9 -4
-2 8 3
```

### 样例输入 #2

```text
5 2
1 5 5 0 3
2 0 2 5 1
5 2 0 5 5
3 7 2 0 1
6 0 4 3 6
```

### 样例输出 #2

```text
0 4 6 1 3
3 1 3 6 1
5 3 0 3 5
2 6 3 1 3
4 0 5 3 6
```

## 提示

### 数据范围

- $ 2 \leq N \leq 500 $；

- $ 1 \leq d \leq 1000 $；

- $ -1000 \leq A_{i, j} \leq 1000 $。

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：ZnPdCo（UID 560700）
- 发布时间：2024-04-02 16:12
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/lkvwf2v2

笑点解析：没有必要将总成本最小化。

---

我们将格子间隔的黑白染色（显然有两种染色方法），对于黑点我们要求它是奇数倍 $d$，对于白点我们要求它是偶数倍 $d$，这样一定满足相邻格子相差至少 $d$。

因为两种染色方法的代价和为 $dN^2$，所以两种方法中至少有一种满足代价小于 $\frac{1}{2}dN^2$，容易实现：

```cpp
ll n, m, ans = 1e15, Case=1;
ll a[N][N], b[N][N], c[N][N];
void solve() {
	input(n, m);
	for(ll i = 1; i <= n; i++) {
		for(ll j = 1; j <= n; j++) {
			input(a[i][j]);
		}
	}
	for(ll x = 0; x <= 1; x ++) {
		ll sum = 0;
		for(ll i = 1; i <= n; i ++) {
			for(ll j = 1; j <= n; j ++) {
				ll k = a[i][j] / m;
				if((i + j + k + x) % 2 == 0) {
					if(a[i][j] < 0) k --;
					else k ++;
				}
				b[i][j] = k * m;
				sum += abs(b[i][j] - a[i][j]);
			}
		}
		if(sum < ans) {
			for(ll i = 1; i <= n; i ++) {
				for(ll j = 1; j <= n; j ++) {
					c[i][j] = b[i][j];
				}
			}
			ans = sum;
		}
	}
	for(ll i = 1; i <= n; i ++) {
		for(ll j = 1; j <= n; j ++) {
			print(c[i][j]);
		}
		putchar('\n');
	}
//	print(ans);
}
```

---

### 题解 2：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：快斗游鹿（UID 356925）
- 发布时间：2024-04-01 13:09
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/h7srq2f2

## 思路

先考虑一个特殊情况，当 $a_{i,j}=0$，且 $d=1$ 时，怎么构造？显然，我们可以把 $i+j$ 为偶数的格子都置成 $1$，或把 $i+j$ 为奇数的格子都置成 $1$，两种方法中总有一种能满足条件。这启发我们可以对 $i+j$ 的奇偶性分类讨论。

可以想到一种最简单的构造方法：

当 $i+j$ 是偶数时，$a_{i,j}=k$。

当 $i+j$ 是奇数时，$a_{i,j}=k+d$。

这样一定可以满足条件，但代价并不优。不过我们注意到，这时对于每个 $a_{i,j}$，将它加上 $x\times 2d$ 后，它一定也能满足条件，因此考虑如下构造：

当 $i+j$ 是偶数时，$a_{i,j}\equiv k\pmod {2d}$。

当 $i+j$ 是奇数时，$a_{i,j}\equiv k+d\pmod {2d}$。

尝试枚举每个可能的 $k$，总时间复杂度 $O(dn^2)$，已经可以通过。

但我们还有更好的解法，注意到 $k=0$ 时或 $k=d$ 时，总有一种情况可以满足条件。如何证明？设 $x=a_{i,j}\bmod 2d$。

当 $0\le x\le d$ 时，$k=0$ 时需要花费的代价为 $x$，$k=d$ 时需要花费的代价为 $d-x$。

当 $d<x<2d$ 时，$k=0$ 时需要花费的代价为 $2d-x$，$k=d$ 时需要花费的代价为 $x-d$。

可以发现，$k=0$ 和 $k=d$ 时两种情况加起来的总代价为 $dn^2$，故必有一种的代价小于 $\dfrac{1}{2}dn^2$。分别讨论两种情况即可。总时间复杂度 $O(n^2)$。

## 代码

```cpp
#include<bits/stdc++.h>
#include <iostream>
#include <string.h>
#include <stdio.h>
#include <vector>
#include <map>
#include <queue>
#include <algorithm>
#include <math.h>
#include <cstdio>
#define int long long
using namespace std;
const int inf=1e18;
const int N=505;
int n,d,a[N][N],b[N][N];
int read(){
	int x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){x=x*10+ch-'0';ch=getchar();}
	return x*f;
}
signed main(){
	//freopen("std.in","r",stdin);
	//ios::sync_with_stdio(0);cin.tie(NULL);cout.tie(NULL);
	n=read();d=read();int mod=2*d;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++)a[i][j]=read(),b[i][j]=a[i][j];
	}
	int cost=0;
	//(i+j)%2=0,a(i,j)mod 2d=k
	//(i+j)%2=1,a(i,j)mid 2d=k+d;
	//k=0,k=d
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			int x=abs(a[i][j])%mod;
			if((i+j)%2==0){
				if(x<=d){
					cost+=x;
					if(a[i][j]<0)a[i][j]+=x;
					else a[i][j]-=x;
				}
				else{
					cost+=(2*d-x);
					if(a[i][j]<0)a[i][j]-=(2*d-x);
					else a[i][j]+=(2*d-x);
				}
				if(x<=d){
					if(b[i][j]<0)b[i][j]-=(d-x);
					else b[i][j]+=(d-x);
				}
				else{
					if(b[i][j]<0)b[i][j]+=(x-d);
					else b[i][j]-=(x-d);
				}
			}
			else{
				if(x<=d){
					cost+=(d-x);
					if(a[i][j]<0)a[i][j]-=(d-x);
					else a[i][j]+=(d-x);
				}
				else{
					cost+=(x-d);
					if(a[i][j]<0)a[i][j]+=(x-d);
					else a[i][j]-=(x-d);
				}
				if(x<=d){
					if(a[i][j]<0)b[i][j]+=x;
					else b[i][j]-=x;
				}
				else{
					if(b[i][j]<0)b[i][j]-=(2*d-x);
					else b[i][j]+=(2*d-x);
				}
			}
		}
	}
	int lim=d*n*n;lim/=2;
	if(cost<=lim){
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++)cout<<a[i][j]<<" ";
			cout<<endl;
		}
		return 0;
	}
	else{
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++)cout<<b[i][j]<<" ";
			cout<<endl;
		}
	}
	return 0;
}

```

---

### 题解 3：AT_agc066_a [AGC066A] Adjacent Difference题解

- 作者：zpy12345（UID 920886）
- 发布时间：2026-08-18 20:27
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rnsznhah

- [我的博客](https://blog.csdn.net/weixin_46785057/article/details/163863452?sharetype=blogdetail&sharerId=163863452&sharerefer=PC&sharesource=weixin_46785057&spm=1011.2480.3001.8118)。

对于数组中任意两个相邻的元素 $x$ 和 $y$，如果满足 $x \equiv d \pmod{2 d} $ 且 $y \equiv 0 \pmod{2 d} $ 显然是合法的。于是我们可以将所有满足 $(i+j) \equiv 1 \pmod{2} $ 的 $a_{i,j}$ 改到最近的满足 $a_{i,j} \equiv d \pmod{2 d} $ 的数，将所有满足 $(i+j) \equiv 0 \pmod{2} $ 的 $a_{i,j}$ 改到最近的满足 $a_{i,j} \equiv 0 \pmod{2 d} $ 的数。或者，我们还可以将所有满足 $(i+j) \equiv 0 \pmod{2} $ 的 $a_{i,j}$ 改到最近的满足 $a_{i,j} \equiv d \pmod{2 d} $ 的数，将所有满足 $(i+j) \equiv1 \pmod{2} $ 的 $a_{i,j}$ 改到最近的满足 $a_{i,j} \equiv 0 \pmod{2 d} $ 的数。

:::success[证明：以上两种方案的总代价是 $nd^2$。]

若 $0 \le (a_{i,j}\bmod 2d) \le d$，则改到最近的满足 $a_{i,j} \equiv 0 \pmod{2 d} $ 的数需要 $(a_{i,j}\bmod 2d)$ 的代价，改到最近的满足 $a_{i,j} \equiv d \pmod{2 d} $ 的数需要 $d-(a_{i,j}\bmod 2d)$ 的代价，两种方案的代价和为 $d$。

若 $d < (a_{i,j}\bmod 2d) \le 2d$，则改到最近的满足 $a_{i,j} \equiv 0 \pmod{2 d} $ 的数需要 $2d-(a_{i,j}\bmod 2d)$ 的代价，改到最近的满足 $a_{i,j} \equiv d \pmod{2 d} $ 的数需要 $(a_{i,j}\bmod 2d)-d$ 的代价，两种方案的代价和为 $d$。

故对于数组中任意一个元素两种方案的代价和为 $d$，所以两种方案的总代价是 $nd^2$。
:::

故至少有一种方案的代价不超过 $\frac{nd^2}{2} $。


:::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,d,a[505][505];
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>d;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++) cin>>a[i][j];
	int s1=0,s2=0;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
		{
			if((i+j)%2) s1+=min((a[i][j]%(2*d)+2*d)%(2*d),2*d-(a[i][j]%(2*d)+2*d)%(2*d)),s2+=max((a[i][j]%(2*d)+2*d)%(2*d)-d,d-(a[i][j]%(2*d)+2*d)%(2*d));
			else s2+=min((a[i][j]%(2*d)+2*d)%(2*d),2*d-(a[i][j]%(2*d)+2*d)%(2*d)),s1+=max((a[i][j]%(2*d)+2*d)%(2*d)-d,d-(a[i][j]%(2*d)+2*d)%(2*d));
		}
	if(s1<s2)
	{
		for(int i=1;i<=n;i++)
		{
			for(int j=1;j<=n;j++)
			{
				int up=(a[i][j]%(2*d)+2*d)%(2*d);
				if(up<=d){
					if((i+j)%2) cout<<a[i][j]-up<<" ";
					else cout<<a[i][j]+d-up<<" ";
				}
				else
				{
					if((i+j)%2) cout<<a[i][j]+d*2-up<<" ";
					else cout<<a[i][j]-(up-d)<<" ";
				}
			}
			cout<<"\n";
		}
	}
	else
	{
		for(int i=1;i<=n;i++)
		{
			for(int j=1;j<=n;j++)
			{
				int up=(a[i][j]%(2*d)+2*d)%(2*d);
				if(up<=d){
					if((i+j)%2==0) cout<<a[i][j]-up<<" ";
					else cout<<a[i][j]+d-up<<" ";
				}
				else
				{
					if((i+j)%2==0) cout<<a[i][j]+d*2-up<<" ";
					else cout<<a[i][j]-(up-d)<<" ";
				}
			}
			cout<<"\n";
		}
	}
	return 0;
} //
```
:::

---

### 题解 4：AGC066A

- 作者：Rainbow_qwq（UID 151935）
- 发布时间：2024-04-03 16:26
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/8dlb3zg1

将网格黑白染色，$i+j$ 为奇数/偶数 标为 黑色/白色。

将黑色格变为 $a_{i,j}\bmod 2d = 0$，白色格变为 $a_{i,j}\bmod 2d = d$。这样代价上界为 $n^2d$，即把 $x$ 移向一个 $2d$ 长度的区间的端点。

但是这样的“期望代价”是 $\frac{1}{2}n^2d$ 的。考虑枚举 $x$，将黑色格变为 $a_{i,j}\bmod 2d = x$，白色格变为 $a_{i,j}\bmod 2d = d+x$，根据鸽巢原理，一定有一种方案代价在 $\frac{1}{2}n^2d$ 之内。

题外话：赛时一开始就想到了这个做法，但以为是 $n^2d$ 的就否定了..

---

### 题解 5：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：__YiChaQAQ__o_O（UID 1159944）
- 发布时间：2026-08-16 10:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/640qfmls

可以发现，对于任意两个数 $x$ 和 $y$，当 $x\equiv y\pmod{d}$ 且 $x \ne y$ 时，$\lvert x-y\rvert \ge d$。

同时我们可以从上面的式子推出来，对于任意两个数 $x$ 和 $y$，当 $x\equiv y\pmod{d}$ 且 $x \bmod 2d \ne y \bmod 2d$ 时，$\lvert x-y\rvert \ge d$。

也就是我们可以通过定义一个 $k$，使得当 $i+j$ 为偶数时，$a_{i,j}\equiv k\pmod{2d}$，否则 $a_{i,j}\equiv k+d\pmod{2d}$。

当 $k=0$ 或 $k=d$ 时必有一解，证明如下：

定义 $x=\lvert a_{i,j}\rvert \bmod 2d$。

当 $k=0$ 时：

如果 $i+j$ 是偶数，则该操作值为 $x$ 和 $2d-x$ 的最小值。

当 $i+j$ 为奇数，该操作值为 $\lvert x-d\rvert$。

当 $k=d$ 时：

如果 $i+j$ 是奇数，则该操作值为 $x$ 和 $2d-x$ 的最小值。

当 $i+j$ 为偶数，该操作值为 $\lvert x-d\rvert$。

可以发现，当 $d<x\le 2d$ 的时候，如果 $i+j$ 为偶数，$k=0$ 和 $k=d$ 时的和为 $2d-x+x-d=d$。

相反，当 $0\le x< 2d$ 的时候，如果 $i+j$ 为偶数，$k=0$ 和 $k=d$ 时的和为 $x+d-x=d$。

综上诉述，对于当 $k=0$ 的每个操作值的绝对值之和和当 $k=d$ 的每个操作值的绝对值之和为 $\sum_{i=1}^{n}\sum_{j=1}^{n}d$，即 $n^2d$。

设两个数 $x$ 和 $y$ 使得他们的和为 $n^2d$，可以发现，对于 $x$ 和 $y$ 任意一种满足条件的取值，$x$ 和 $y$ 均至少有一个数小于等于 $\frac{n^2d}2$。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define R read()
#define int long long
int R{
	int re=0,fg=1;
	char c;
	while (1){
		c=getchar();
		if (('0'<=c and c<='9') or c=='-')	break;
	}
	if (c=='-')	c='0',fg=-1;
	while (1){
		re=re*10+c-'0';
		c=getchar();
		if (!(('0'<=c and c<='9') or c=='-'))	break;
	}
	return re*fg;
}
const int N=505;
int a[N][N];
int m,n,d;
signed main(){
	n=R,d=R;
	for (int i=1;i<=n;i++)
		for (int j=1;j<=n;j++){
			a[i][j]=R;
			int x=abs(a[i][j])%(2*d);
			if (i%2==j%2)	m+=min(x,2*d-x);
			else	m+=abs(x-d);
		}
	for (int i=1;i<=n;i++){
		for (int j=1;j<=n;j++){
			int x=abs(a[i][j])%(2*d);
			if ((i+j+(m<=n*n*d/2))%2==1)	cout<<(a[i][j]+((a[i][j]<0)?(-1):(1))*(-x+(x>d)*2*d))<<" ";
			else	cout<<(a[i][j]+((a[i][j]<0)?(-1):(1))*(d-x))<<" ";
		}
		cout<<'\n';
	}
}
```

---

### 题解 6：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-08-16 18:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kv0mnfgw

按照 $i+j\bmod 2$ 黑白染色。黑色取最近的偶数倍 $d$，白色取最近的奇数倍 $d$。这样显然合法。

当然也能交换黑白。

对于每个数，两次选择的数为 $xd$ 和 $(x+1)d$。此时奇偶性不同。对于 $a_i$，两次的代价和为 $d$。

整个矩阵两种方案代价和 $=nd^2$。因此两者中必有一个符合条件。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=505;
int a[maxn][maxn],d,n,b[maxn][maxn];
int near(int x,bool p){
    int u=x/d,v=(x+d-1)/d;
    if(p==0){//偶数d
        if(u&1)u--;
        if(v&1)v++;
    }
    else{
        if(!(u&1))u--;
        if(!(v&1))v++;
    }
    u*=d,v*=d;
    if(abs(u-x)<abs(v-x))return u;
    else return v;
}
void solve(bool p){
    int dt=0;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if((i+j)&1)b[i][j]=near(a[i][j],p);
            else b[i][j]=near(a[i][j],!p);
            dt+=abs(a[i][j]-b[i][j]);
        }
    }
    if(dt*2<=n*n*d){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n;j++)cout<<b[i][j]<<' ';
            cout<<endl;
        }
        exit(0);
    }
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    cin>>n>>d;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++)cin>>a[i][j];
    }
    for(int p=0;p<=1;p++)solve(p);
    return 0;
}
```

---

### 题解 7：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：DF_G（UID 1369879）
- 发布时间：2026-08-16 10:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qwm8f1m0

当 $d=1$ 时，显然有奇数与偶数的差需要满足 $≥1$。那么只需要区分奇数与偶数即可。\
考虑黑白染色，合法方案有：
- 把黑格染成奇数，把白格染成偶数必定是合法方案
- 把黑格染成偶数，把白格染成奇数也是合法方案。
  
这两种方案的代价和为 $n^2$，显然一定有一种方案满足 $ans≤\frac{n^2}{2}$。\
那么我们对于 $n≠1$ 仍然区分奇偶。设是 $d$ 的奇数倍的数我们成为“奇数”，否则称其为“偶数”。
考虑黑白染色，合法方案有：
- 把黑格染成“奇数”，把白格染成“偶数”必定是合法方案
- 把黑格染成“偶数”，把白格染成“奇数”也是合法方案。

相同的，这两种方案的代价和为 $n^2$，显然一定有一种方案满足 $ans≤\frac{n^2}{2}$。
::::info[正确性证明]
利用网格黑白染色的相邻异色性质，相邻格子分别取 $d$ 的奇数倍与偶数倍，即可保证两者差值必为 $d$ 的奇数倍。
::::
```
#include<bits/stdc++.h>
using namespace std;

/*

*/
const int N = 505;
int n,d;
int a[N][N],c[N][N];
int b1[N][N],b2[N][N];
int main(){
	scanf("%d%d",&n,&d);
	for(int i = 1;i <= n;i ++) {
		for(int j = 1;j <= n;j ++) {
			scanf("%d",&a[i][j]);
			c[i][j] = (i + j) % 2;
		}
	}
	//情况1 ：改被染成白色的点
	int ans1 = 0;
	for(int i = 1;i <= n;i ++) {
		for(int j = 1;j <= n;j ++) {
			if(!c[i][j]) {
				int cs = abs(a[i][j] / d);
				if(!(cs & 1)) b1[i][j] = cs * d * (a[i][j] < 0 ? -1 : 1);
				else b1[i][j] = (cs + 1) * d * (a[i][j] < 0 ? -1 : 1);
			} else{
				int cs = abs(a[i][j] / d);
				if(cs & 1) b1[i][j] = cs * d * (a[i][j] < 0 ? -1 : 1);
				else b1[i][j] = (cs + 1) * d * (a[i][j] < 0 ? -1 : 1);
			}
			ans1 = ans1 + abs(b1[i][j] - a[i][j]); 
		}
	}
	//情况2 ：改被染成黑色的点
	int ans2 = 0;
	for(int i = 1;i <= n;i ++) {
		for(int j = 1;j <= n;j ++) {
			if(c[i][j]) {
				int cs = abs(a[i][j] / d);
				if(!(cs & 1)) b2[i][j] = cs * d * (a[i][j] < 0 ? -1 : 1);
				else b2[i][j] = (cs + 1) * d * (a[i][j] < 0 ? -1 : 1);
			} else{
				int cs = abs(a[i][j] / d);
				if(cs & 1) b2[i][j] = cs * d * (a[i][j] < 0 ? -1 : 1);
				else b2[i][j] = (cs + 1) * d * (a[i][j] < 0 ? -1 : 1);
			}
			ans2 = ans2 + abs(b2[i][j] - a[i][j]); 
		}
	}
	if(ans1 < ans2) {
		for(int i = 1;i <= n;i ++) {
			for(int j = 1;j <= n;j ++) {
				printf("%d ",b1[i][j]);
			}
			puts("");
		}
	} else {
		for(int i = 1;i <= n;i ++) {
			for(int j = 1;j <= n;j ++) {
				printf("%d ",b2[i][j]);
			}
			puts("");
		}
	}
	return 0;
}
```

---

### 题解 8：code / 题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-08-03 10:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lvcu4649

这也太难发现了。/ll

---

考虑强化问题，我们构造一个图使得其黑白染色后，对于所有黑点有 $a_{i,j}\equiv 0\pmod{2d}$，所有白点有 $a_{i,j}\equiv d\pmod{2d}$。  
显然这样的图一定满足原题的限制。

显然一组黑白染色可以反转颜色得到另一种染色方案，对于一个点，在两个染色方案中增加和减少的移动距离容易发现恰等于 $d$，所以我们得出结论：两个染色方案的操作次数和为 $dn^2$。

那显然操作次数较小的染色方案一定满足这个题的要求，做完了。

---

### 题解 9：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：niu_zh（UID 731149）
- 发布时间：2026-07-20 16:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/maai81ll

## 思路

$\frac{1}{2}dn^2$ 这个限制比较特别，先看一看为什么一定能达到这个限制。

考虑所有数都为 $0$ 的情况。一种比较显然的修改方式是给网格黑白染色，然后给所有黑色格子加 $d$，或者给所有白色格子加 $d$。这两种方案中，修改成本较小的那个显然不超过 $\frac{1}{2}dn^2$。

再考虑 $d=1$ 的情况。仍然对网格黑白染色，让一种颜色的格子全部满足 $a_{i,j}\equiv 0\pmod 2$，另一种颜色的格子全部满足 $a_{i,j}\equiv 1\pmod 2$。由于相邻格子的颜色不同，它们修改后的奇偶性也不同，因此两数一定不相等，即相邻两项之差的绝对值至少为 $1$。

考虑怎么从 $d=1$ 拓展到一般情况。注意到上面的 $\equiv 0\pmod 2$ 和 $\equiv 1\pmod 2$ 本质上可以推广为 $\equiv k\pmod {2d}$ 和 $\equiv k+d\pmod {2d}$，其中 $0\leq k<d$。

如果两个相邻格子分别满足这两个同余条件，那么它们的差一定满足 $a_{i,j}-a_{x,y}\equiv d\pmod {2d}$。因此不可能 $-d<a_{i,j}-a_{x,y}<d$。也就是说，相邻两项之差的绝对值至少为 $d$。

接下来只需要把每个格子修改为距离最近的满足一个同余条件的整数。由于 $\equiv k\pmod{2d}$ 和 $\equiv k+d\pmod{2d}$ 这两种数在数轴上交替出现，间隔始终为 $d$，所以一个数修改到这两种数的最小成本之和恰好为 $d$。因此，每个格子在两种方案中的成本之和都是 $d$，所以两种方案的总成本之和就是 $dn^2$，其中较小的方案不超过 $\frac{1}{2}dn^2$。

因此，对任意固定的 $k$ 都一定存在满足限制的方案。特别地，直接取 $k=0$ 就已经足够。

## code

注意一个数要变成离它较近的 $2td$ 或 $(2t+1)d$，而不是较小的。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=500+10;
int a[N][N];
int t1[N][N],t2[N][N];
int ans[N][N];
int getn(int x,int r,int mod)
{
	int rem=(x-r)%mod;
	if(rem<0)
	{
		rem+=mod;
	}
	int low=x-rem;
	int high=low+mod;
	if(x-low<=high-x)
	{
		return low;
	}
	return high;
}
signed main()
{
	int n,d;
	cin>>n>>d;
	for(int i=1; i<=n; i++)
	{
		for(int j=1; j<=n; j++)
		{
			cin>>a[i][j];
		}
	}
	int mod=2*d;
	int cnt1=0,cnt2=0;
	for(int i=1; i<=n; i++)
	{
		for(int j=1; j<=n; j++)
		{
			t1[i][j]=getn(a[i][j],0,mod);
			t2[i][j]=getn(a[i][j],d,mod);
			int c1=abs(a[i][j]-t1[i][j]);
			int c2=abs(a[i][j]-t2[i][j]);
			if((i+j)%2==1)
			{
				cnt1+=c1;
				cnt2+=c2;
			}
			else
			{
				cnt1+=c2;
				cnt2+=c1;
			}
		}
	}
	bool choose1=(cnt1<=cnt2);
	int cnt=0;
	for(int i=1; i<=n; i++)
	{
		for(int j=1; j<=n; j++)
		{
			if(choose1)
			{
				if((i+j)%2==1)
				{
					ans[i][j]=t1[i][j];
				}
				else
				{
					ans[i][j]=t2[i][j];
				}
			}
			else
			{
				if((i+j)%2==1)
				{
					ans[i][j]=t2[i][j];
				}
				else
				{
					ans[i][j]=t1[i][j];
				}
			}
			cout<<ans[i][j]<<' ';
			cnt+=abs(a[i][j]-ans[i][j]);
		}
		cout<<'\n';
	}
	return 0;
}
```

---

### 题解 10：[AGC066A] Adjacent Difference

- 作者：xixihaha2021（UID 595180）
- 发布时间：2024-12-24 19:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tgm6fj68

# [[AGC066A] Adjacent Difference](https://www.luogu.com.cn/problem/AT_agc066_a)
## 题意简述
给定一个矩阵，每次操作可以选择一个 $x \in \mathbb{Z}$，将某一项加上 $x$。希望通过若干次操作使得矩阵相邻项的差值不小于 $d$，使得 $\sum |x| \le \frac{1}{2}dn^2$。求一个满足要求的答案矩阵。
## 思路简述
将每个位置 $a_{i,j}$ 按照 $i+j$ 的奇偶性分类，要求其中一类均为 $2kd(k \in \mathbb{Z})$ 形式，另一类均为 $(2k+1)d(k \in \mathbb{Z})$ 形式，则符合题意。如上是容易的，即对每个位置找到最近的相应形式的数并进行修改即可。

显然有 $2$ 种分类，则分类讨论，只需如上两类情况种必存在一种合法即可。显然两种情况的 $\sum |x|$ 的平均值为 $\frac{1}{2}dn^2$，故其中必有一项不大于 $\frac{1}{2}dn^2$。

时间复杂度 $O(dn^2)$，空间复杂度 $O(n^2)$。
## 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n,d,sum,a[505][505],b[505][505],tmp;
ll read(){
	ll x = 0;
	bool f = true;
	char ch = getchar();
	while(!isdigit(ch)){
		if(ch == '-')f = !f;
		ch = getchar();
	}
	while(isdigit(ch))x = x * 10 + ch - '0',ch = getchar();
	return x * f * 2 - x;
}
ll write(ll x,string ch){
	ll f = 1,L = ch.size(),tmp = x;
	if(tmp < 0){
		putchar('-');
		tmp *= -1;
	}
	while(f <= tmp)f *= 10;
	if(tmp)f /= 10;
	while(f){
		putchar(tmp / f + '0');
		tmp -= (tmp / f * f),f /= 10;
	}
	for(ll i = 0;i <= L - 1;i++)putchar(ch[i]);
	return x;
}
int main(){
	n = read(),d = read();
	for(ll i = 1;i <= n;i++)for(ll j = 1;j <= n;j++)a[i][j] = read();
	for(ll k = 0;k <= d * 2;k++,sum = 0){
		for(ll i = 1;i <= n;i++){
			for(ll j = 1;j <= n;j++){
				tmp = a[i][j] - (a[i][j] % (d * 2) + d * 2) % (d * 2) + k * ((i + j) % 2) + ((k + d) % (d * 2)) * ((i + j + 1) % 2);
				if(tmp > a[i][j])tmp -= d * 2;
				if(a[i][j] - tmp < tmp + d * 2 - a[i][j])sum += a[i][j] - tmp,b[i][j] = tmp;
				else sum += tmp + d * 2 - a[i][j],b[i][j] = tmp + d * 2;
			}
		}
		if(sum <= n * n * d / 2){
			for(ll i = 1;i <= n;i++){
				for(ll j = 1;j <= n;j++)write(b[i][j]," ");
				puts("");
			}
			return 0;
		}
	}
	return 0;
}
```

---

### 题解 11：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：_HCl_（UID 542879）
- 发布时间：2024-04-06 09:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1sflxce4

非常好玩的一道题。

# AGC066A Adjacent Difference 题解

**题意简述**

给定方阵 $A$，对 $A$ 中每个数加减一个数，使得相邻两数的差值大于等于 $d$，并且操作数的绝对值之和小于等于 $\frac{1}{2}dn^2$。

**思路引导**

考虑黑白间隔染色。意图通过操作，使得黑色方格的数是 $d$ 的奇数倍，白色方格的数是 $d$ 的偶数倍。容易证明，经过这样的操作，可以使得不同颜色的格子差值大于等于 $d$。

发现这样的染色方式有两种，并且两种染色方式的花费之和等于 $dn^2$。这是因为每个格子在两种染色方式中的操作，一种是向上加到 $d$ 的整数倍，一种是向下减到 $d$ 的整数倍，因此两个操作花费和就是 $d$。

那么就有，两种染色方式中，必定有一种染色方式的操作花费小于等于 $\frac{1}{2}dn^2$。

**代码**

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1001;
int n,d;
int a[N][N],b[2][N][N],sum[2];
int M(int x,int m){
	while(x<0)x+=m;
	return x%m;
}
int main(){
	cin>>n>>d;
	for(int i=1;i<=n;++i)
		for(int j=1;j<=n;++j){
			scanf("%d",&a[i][j]);
			int f=(i+j)%2;
			int mod=M(a[i][j],d);
			int tmp=a[i][j]-mod;
			int f2=M(tmp/d,2);
			b[f2^f][i][j]=tmp,sum[f2^f]+=mod;
			b[f2^f^1][i][j]=tmp+d,sum[f2^f^1]+=d-mod;
		}
	int lim=(d*n*n)>>1,f;
	if(sum[0]<=lim)f=0;
	else f=1;
	for(int i=1;i<=n;++i){
		for(int j=1;j<=n;++j)cout<<b[f][i][j]<<" ";
		cout<<"\n";
	}
	return 0;
}
```

---

### 题解 12：【题解】AT_agc066_a [AGC066A] Adjacent Difference

- 作者：TLE_Automat（UID 116060）
- 发布时间：2024-04-04 00:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3m5wcdnq

## 题目链接

[https://atcoder.jp/contests/agc066/tasks/agc066_a](https://atcoder.jp/contests/agc066/tasks/agc066_a)

## 题目大意

给定一个 $N \times N$ 的方阵 $A_{i, j}$ 和一个正整数 $d$。每次可以花费 $x$ 的代价将矩阵的某一个位置加上 $x$ 或减去 $x$。请构造一种方案使得方阵中所有相邻位置的差的绝对值大于等于 $d$，且代价之和小于等于 $\frac{1}{2}N^{2}d$。

## 数据范围

- $2\le N \le 500$
- $1\le d \le 1000$
- $-1000 \le A_{i, j} \le 1000$

## 解题思路

先说结论：

1. 将方阵黑白染色，然后将**黑色**的位置变为 $\bmod 2d = 0$ 的最近的数，将**白色**的位置变为 $\bmod 2d = d$ 的最近的数，假设代价此为 $c_0$​。
2. 将方阵黑白染色，然后将**白色**的位置变为 $\bmod 2d = 0$ 的最近的数，将**黑色**的位置变为 $\bmod 2d = d$ 的最近的数，假设代价此为 $c_1$。

则上述两种情况中必有一种满足条件。

证明：

由于上述构造中黑白相邻位置的差的绝对值至少为 $d$，所以满足第一个条件。

考虑第二个条件。假设把一个位置上的数变为 $\bmod 2d = 0$ 的最近数的代价为 $x$，变为 $\bmod 2d = d$ 的最近的数的代价为 $y$，那么一定有 $x + y = d$。这就意味着 $c_0 + c_1 = N ^ {2} d$，则 $c_0$ 和 $c_1$ 中必有一个小于等于 $\frac{1}{2}N^{2}d$。

## 参考代码

[https://atcoder.jp/contests/agc066/submissions/51989697](https://atcoder.jp/contests/agc066/submissions/51989697)

---

### 题解 13：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：zhangxuanrui0422（UID 1135546）
- 发布时间：2026-08-16 11:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/epbjfp59

考虑按格点分类改数。我们将满足 $(i+j)\equiv1(\bmod 2)$ 的点叫奇点，反之不满足的叫偶点。

在奇点上，我们让 $a_{i,j}$ 变成 $d$ 的奇数倍。
在偶点上，我们让 $a_{i,j}$ 变成 $d$ 的偶数倍。\
这样操作出来的我们称作 $B$ 数组。\
再将奇偶点的倍数互换，操作出来的称作 $C$ 数组。

输出 $B$ 数组和 $C$ 数组中代价较小的即可。

:::info[证明]
$a_{i,j}$ 在它最近的奇数倍 $d$ 和偶数倍 $d$ 之间，$a_{i,j}$ 的波动范围不超过 $d$。\
所以 $B$ 数组的代价和与 $C$ 数组的代价和总共为 $dn^2$。\
因此必定存在数组代价小于等于 $\frac{1}{2}dn^2$。
:::
:::success[code]
```
#include<bits/stdc++.h>
#define ll long long
#define N 505
using namespace std;
ll read(){
	ll x=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9'){x=x*10+c-'0';c=getchar();}
	return x*f;
}
ll n,d,res;
ll a[N][N],b[N][N],c[N][N];

int main(){
	n=read(),d=read();
	for(int i=1;i<=n;++i)
		for(int j=1;j<=n;++j)
			a[i][j]=read();
	ll tot1=0,tot2=0;
	for(int i=1;i<=n;++i){
		for(int j=1;j<=n;++j){
			if((i+j)&1){
				res=a[i][j]/d;
				if(res&1){//res*d,(res+2)*d
					if(abs(a[i][j]-res*d)<abs(a[i][j]-(res+2)*d))
						b[i][j]=res*d,tot1+=abs(a[i][j]-res*d);
					else b[i][j]=(res+2)*d,tot1+=abs(a[i][j]-(res+2)*d);
				}else{//(res-1)*d,(res+1)*d
					if(abs(a[i][j]-(res-1)*d)<abs(a[i][j]-(res+1)*d))
						b[i][j]=(res-1)*d,tot1+=abs(a[i][j]-(res-1)*d);
					else b[i][j]=(res+1)*d,tot1+=abs(a[i][j]-(res+1)*d);					
				}
			}else{
				res=a[i][j]/d;
				if((res&1)==0){//res*d,(res+2)*d
					if(abs(a[i][j]-res*d)<abs(a[i][j]-(res+2)*d))
						b[i][j]=res*d,tot1+=abs(a[i][j]-res*d);
					else b[i][j]=(res+2)*d,tot1+=abs(a[i][j]-(res+2)*d);
				}else{//(res-1)*d,(res+1)*d
					if(abs(a[i][j]-(res-1)*d)<abs(a[i][j]-(res+1)*d))
						b[i][j]=(res-1)*d,tot1+=abs(a[i][j]-(res-1)*d);
					else b[i][j]=(res+1)*d,tot1+=abs(a[i][j]-(res+1)*d);					
				}			
			}
		}
	}
	for(int i=1;i<=n;++i){
		for(int j=1;j<=n;++j){
			if(((i+j)&1)==0){
				res=a[i][j]/d;
				if(res&1){//res*d,(res+2)*d
					if(abs(a[i][j]-res*d)<abs(a[i][j]-(res+2)*d))
						c[i][j]=res*d,tot2+=abs(a[i][j]-res*d);
					else c[i][j]=(res+2)*d,tot2+=abs(a[i][j]-(res+2)*d);
				}else{//(res-1)*d,(res+1)*d
					if(abs(a[i][j]-(res-1)*d)<abs(a[i][j]-(res+1)*d))
						c[i][j]=(res-1)*d,tot2+=abs(a[i][j]-(res-1)*d);
					else c[i][j]=(res+1)*d,tot2+=abs(a[i][j]-(res+1)*d);					
				}
			}else{
				res=a[i][j]/d;
				if((res&1)==0){//res*d,(res+2)*d
					if(abs(a[i][j]-res*d)<abs(a[i][j]-(res+2)*d))
						c[i][j]=res*d,tot2+=abs(a[i][j]-res*d);
					else c[i][j]=(res+2)*d,tot2+=abs(a[i][j]-(res+2)*d);
				}else{//(res-1)*d,(res+1)*d
					if(abs(a[i][j]-(res-1)*d)<abs(a[i][j]-(res+1)*d))
						c[i][j]=(res-1)*d,tot2+=abs(a[i][j]-(res-1)*d);
					else c[i][j]=(res+1)*d,tot2+=abs(a[i][j]-(res+1)*d);					
				}			
			}
		}
	}
	if(tot1<tot2){
		for(int i=1;i<=n;++i){
			for(int j=1;j<=n;++j){
				cout<<b[i][j]<<" ";
			}
			cout<<"\n";
		}
	}else{
		for(int i=1;i<=n;++i){
			for(int j=1;j<=n;++j){
				cout<<c[i][j]<<" ";
			}
			cout<<"\n";
		}
	}
	return 0;
}

```
:::

---

### 题解 14：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：#SUSPENDED#（UID 1152799）
- 发布时间：2026-08-16 10:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vziafdek

## 思路

集训的时候遇到的，比较好的思维题，其实我感觉不是非常脑电波，题解将仔细描述我的思考过程。做构造题的时候，我们可以从**限制**先去入手分析。

这里要求我们的差值必须大于等于 $d$，总代价不超过 $\frac{1}{2}dN^2$，于是我们尝试造一个 Hack 把它 Hack 到 $\frac{1}{2}dN^2$。可能这种方法也叫**从特殊情况入手**。

其实造这个 Hack 是简单的，构造一个全部相同的矩阵即可。对于这个简单的构造情况，一种一般的做法是对于 $(i+j)\bmod n=1$ 的位置全部加上 $x$，其余位置全部减去 $y$，其中满足 $x+y=d$。

这启发我们将矩阵按照**行列之和的奇偶性**分类，并且对于每一组格子，都正好构造差值为 $d$ 的**倍数**。

第一部分应该是显然的，第二部分是怎么想出来的呢？首先差值为 $d$ 显然是不优秀的，因为可能 $d$ 很小而 $A_{i,j}$ 的差值很大，所以这样无法达到题目要求的约束。那么稍微放宽一下限制就是差值为 $d$ 的倍数。

差值为 $d$ 的倍数的构造有很多可能，但是为了方便，我们强化限制，直接令每一个数都是 $d$ 的倍数，差值就全都是 $d$ 的倍数了。然后为了避免出现差值为 $0$ 的情况，我们可以按照行列之和奇偶性对于矩阵黑白染色，黑色的令其为 $d$ 的**偶数倍**，白色的令其为 $d$ 的**奇数倍**。

容易发现有两种黑白染色方案，其中方案的本质区别就是第一种方案中为奇数倍，第二种方案为偶数倍。容易发现每一个选点都正好夹在一个奇数倍和偶数倍之间，所以两种方案代价之和为 $dN^2$，根据**鸽巢原理**肯定有一组满足限制。或者也可以感性理解，就是一个点在长度为 $l$ 的线段中离两端的最小距离期望是 $\frac{l}{4}$ 可以推出这种方案期望代价是对的。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;

const int N = 500 + 5;
int n, d, a[N][N], col[N][N], sum;

void work(int x) {
	for(int i = 1; i <= n; i ++ ) {
		for(int j = 1; j <= n; j ++ ) {
			if((i + j) % 2 == x) { //黑色格子，要求其是d的偶数倍 
				if(((a[i][j] / d) & 1) == 1) {
					col[i][j] = d * (a[i][j] / d + 1) - a[i][j];
					sum += abs(col[i][j]);
				} else {
					col[i][j] = d * (a[i][j] / d) - a[i][j];
					sum += abs(col[i][j]);
				}
			} else { //白色格子 ，要求其是d的奇数倍 
				if(((a[i][j] / d) & 1) == 1) {
					col[i][j] = d * (a[i][j] / d) - a[i][j];
					sum += abs(col[i][j]);
				} else {
					col[i][j] = d * (a[i][j] / d + 1) - a[i][j];
					sum += abs(col[i][j]);
				}
			}
		}
	}
}

signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> d;
	for(int i = 1; i <= n; i ++ ) {
		for(int j = 1; j <= n; j ++ ) cin >> a[i][j], a[i][j] += 1000; //防止负数 
	}
	work(0);
	if(sum <= d * n * n / 2) {
		for(int i = 1; i <= n; i ++ ) {
			for(int j = 1; j <= n; j ++ ) cout << a[i][j] + col[i][j] - 1000 << " ";
			cout << endl;
		}
		return 0;
	}
	work(1);
	for(int i = 1; i <= n; i ++ ) {
		for(int j = 1; j <= n; j ++ ) cout << a[i][j] + col[i][j] - 1000 << " ";
		cout << endl;
	}
	return 0;
}

```

---

### 题解 15：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：CocoonBroken（UID 1040109）
- 发布时间：2026-01-22 21:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lufqwlhl

题意已经够简洁了不再赘述。

思路：

考虑先将题目弱化，考虑 $d$ 为 $1$ 时怎么做。很容易想到将棋盘黑白染色。我们选择黑色里的数为奇数，白色里的数为偶数，或者相反。容易发现，两种方案修改次数之和 $\le dn^2$。那么取修改次数小的方案即可，此时修改次数 $\le \frac{1}{2}dn^2$。

考虑拓展到 $d \ne 1$。那我们可以将 $x \equiv d \pmod {2d}$ 的 $x$ 看做“奇数”，$x \equiv 0 \pmod {2d}$ 的 $x$ 看做“偶数”。容易发现，我们可以做到小于 $d$ 次操作将一个数变为“奇数”或者“偶数”。然后我们还能惊奇的发现，黑白染色后在棋盘上运用类似上文的两种方法的操作之和 $\le dn^2$，那么取修改次数小的方案就可以了，此时修改次数 $\le \frac{1}{2}dn^2$。

[记录](https://atcoder.jp/contests/agc066/submissions/72624037)。

---

### 题解 16：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2025-07-26 09:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j83s9ovd

简单题。

对网格图黑白染色，将相邻限制放到黑白之间，由于希望相邻差大于等于 $d$，我们考虑将每个点的值按照黑白错开。

不妨把值域按照 $d$ 分块，一个数可以调整为 $d \times i$ 或者 $d \times (i+1)$，考虑把黑格调为 $d$ 的奇数倍，白格调为 $d$ 的偶数倍，那么相邻项一定至少差 $d$，但是这种方案的操作次数可能有 $d \times n^2$，注意这种调整方案的操作次数和将网格图的颜色翻转后的调整方案的操作次数之和恰好是 $d \times n^2$，所以两个方案中选取合法的就行。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 514;
int a[maxn][maxn],n,d,b[maxn][maxn];
signed main(){
	cin>>n>>d;
	long long res=0;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			cin>>a[i][j];
			a[i][j]+=1000;
			int z=a[i][j]/d;
			if(((i+j)&1)^(z&1)==1){
				z++;
			}
			b[i][j]=z*d;
			res+=abs(a[i][j]-b[i][j]);
		}
	}
	if(2*res>d*n*n){
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				int z=a[i][j]/d;
				if(((i+j+1)&1)^(z&1)==1){
					z++;
				}
				b[i][j]=z*d;
			}
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++) cout<<b[i][j]-1000<<" ";
		cout<<"\n";
	}
	return 0;
}

```

---

### 题解 17：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：bamboo12345（UID 369181）
- 发布时间：2025-07-22 20:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fqr1ct3u

并不困难的题。

题意：很简单了，不再赘述。

做法：

注意到我们只需要给出来一种构造就行了，不用最小化任何东西，我们可以考虑直接黑白染色，然后考虑让黑色点成为奇数倍的 $d$，白点成为偶数倍的 $d$，或者相反。

因为注意到对于一个点，要不然向上取，要不然向下取，所两种方法总共是 $n^2d$ 的代价的，一定有一种可以达成。

然后一点实现上的细节，当一个数是负数且不满足我们要求的奇偶性时，我们会让他向下取，整数则向上取。

代码：

```
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn = 505, mod = 998244353, N = 6000;
int n, a[maxn][maxn], k, b[maxn][maxn];
signed main() {
	cin >> n >> k;
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			cin >> a[i][j];
	int sum = 0;
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= n; j++) {
			int t = a[i][j] / k;
			if((i + j + t) % 2)
				t += (a[i][j] >= 0 ? 1 : -1);
			sum += abs(a[i][j] - t * k);
			b[i][j] = t * k;
		}
	}
	if(sum * 2 > n * n * k) {
		for (int i = 1; i <= n; i++) {
			for (int j = 1; j <= n; j++) {
				int t = a[i][j] / k;
				if((i + j + t) % 2 == 0)
					t += (a[i][j] >= 0 ? 1 : -1);
				sum += abs(a[i][j] - t * k);
				b[i][j] = t * k;
			}
		}
	}
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			cout << b[i][j] << (j == n ? '\n' : ' ');
	return 0;
}
/*
2 
1 3
2 4
*/
```

---

### 题解 18：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：WaterM（UID 943083）
- 发布时间：2025-07-22 15:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zwbz7onj

首先将矩阵黑白染色。目标是将所有的黑色格子变成 $d$ 的奇数倍，白色格子变成 $d$ 的偶数倍。

一种可行的方案是，黑（白）格子都变成**距离自身最近的**奇数（偶数）倍的 $d$。显然这种方案下，每个格子加减的数不会超过 $d$。但是这时总代价最大可能是 $dn^2$。

考虑与之对称的方案，令黑色格子变成 $d$ 的偶数倍，白色格子变成 $d$ 的奇数倍。因为一个数肯定夹在一个【奇数倍的 $d$】和【偶数倍的 $d$】之间。所以每个格子在两种方案种的代价和是 $d$。故两种方案的总代价是 $dn^2$。

根据鸽巢原理，取较小代价的方案符合条件。

---

### 题解 19：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：chenhouyuan（UID 671756）
- 发布时间：2025-07-18 20:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kgkgadvc

~~喜欢这种没有数据结构和算法的题。~~

首先 $d$ 的任意奇数倍和 $d$ 的任意偶数倍之差大于 $d$ 是显然的，所以我们考虑对方阵黑白染色，黑点改为相差最小的 $d$ 的奇数倍，白点改为相差最小的 $d$ 的偶数倍，在反过来做一遍，即黑变偶数倍，白变奇数倍。由于一个数与最近的 $d$ 的奇数倍和偶数倍之差之和为 $d$，所以上述两种更改方案的代价和为 $dn^2$，所以必有一种的代价小于 $\frac{1}{2}dn^2$，输出即可。
##### AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=505;
int a[N][N],n,d,ans1,ans2,b[N][N],c[N][N];
int f1(int x){
	int f=1;
	if(x<0){
		f=-1;
		x=-x;
	}
	int tmp=x/d;
	if(tmp%2)return tmp*d*f;
	else return (tmp+1)*d*f;
}
int f0(int x){
	int f=1;
	if(x<0){
		f=-1;
		x=-x;
	}
	int tmp=x/d;
	if(tmp%2==0)return tmp*d*f;
	else return (tmp+1)*d*f;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>d;
	for(int i=0;i<n;i++){
		for(int j=0;j<n;j++){
			cin>>a[i][j];
		}
	}
	for(int i=0;i<n;i++){
		for(int j=0;j<n;j++){
			if((i+j)%2){
				b[i][j]=f1(a[i][j]);
			}
			else{
				b[i][j]=f0(a[i][j]);
			}
			ans1+=abs(b[i][j]-a[i][j]);
		}
	}
	for(int i=0;i<n;i++){
		for(int j=0;j<n;j++){
			if((i+j)%2==0){
				c[i][j]=f1(a[i][j]);
			}
			else{
				c[i][j]=f0(a[i][j]);
			}
			ans2+=abs(c[i][j]-a[i][j]);
		}
	}
	if(ans1<=0.5*d*n*n){
		for(int i=0;i<n;i++){
			for(int j=0;j<n;j++){
				cout<<b[i][j]<<' ';
			}
			cout<<'\n';
		}
	}
	else{
		for(int i=0;i<n;i++){
			for(int j=0;j<n;j++){
				cout<<c[i][j]<<' ';
			}
			cout<<'\n';
		}
	}
	return 0;
}
```

---

### 题解 20：题解：AT_agc066_a [AGC066A] Adjacent Difference

- 作者：Y0uS1r（UID 556914）
- 发布时间：2026-01-21 16:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pxv3fvnv

## 分析
强化条件，先考虑当 $d=1$ 时怎么做。发现奇数和偶数的差必定 $\geq 1$。那么我们把棋盘黑白染色，则把黑格染成奇数，把白格染成偶数必定是合法方案；同样的，把黑格染成偶数，把白格染成奇数也是合法方案。这两种方案的代价和为 $n^2$，则必有一种方案代价 $\leq \frac{1}{2}n^2$。

现在考虑 $d\neq 1$ 怎么做。我们不妨设 $d$ 的奇数倍是“奇数”，$d$ 的偶数倍是“偶数”。那么我们把黑格染成“奇数”，把白格染成“偶数”是合法方案；把黑格染成“偶数”，把白格染成“奇数”也是合法方案。这两种方案的代价和为 $dn^2$，则必有一种方案代价 $\leq \frac{1}{2}dn^2$。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
int n, d, a[505][505], b[505][505];
inline bool color(int i, int j) { return (i + j) % 2; }
inline int calc(int x, bool c) {
    int tp = 1 - 2 * (x < 0); x = abs(x); int k = x / d;
    if(k % 2 == c) return k * d * tp; else return (k + 1) * d * tp;
}
int work(bool c) {
    int sum = 0;
    for(int i = 1; i <= n; i++)
        for(int j = 1; j <= n; j++)
            if(color(i, j) == c) b[i][j] = calc(a[i][j], 0), sum += abs(b[i][j] - a[i][j]);
            else b[i][j] = calc(a[i][j], 1), sum += abs(b[i][j] - a[i][j]);
    return sum;
}
int main() {
    scanf("%d%d", &n, &d); for(int i = 1; i <= n; i++) for(int j = 1; j <= n; j++) scanf("%d", &a[i][j]);
    if(work(0) < work(1)) work(0); else work(1);
    for(int i = 1; i <= n; i++) { for(int j = 1; j <= n; j++) printf("%d ", b[i][j]); printf("\n"); }
    return 0;
}
```

---

### 题解 21：[AGC066A] Adjacent Difference 题解

- 作者：Phartial（UID 376161）
- 发布时间：2024-04-04 23:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/27snsz3i

幽默构造。

考虑直接钦定 $A_{i,j}-A_{i+1,j}\equiv d\pmod{2d}$，设 $k\equiv A_{1,1}\pmod{2d}$（这里指的是操作后的 $A_{1,1}$），则：

- 对 $i+j\equiv 0\pmod 2$，有 $A_{i,j}\equiv k\pmod{2d}$；
- 对 $i+j\equiv 1\pmod 2$，有 $A_{i,j}\equiv k+d\pmod{2d}$；

容易最小化使 $A$ 满足这两条约束的操作次数，但还有一个问题是最小的操作次数还是可能超过 $\frac{1}{2}dN^2$。

一种想法是考察 $k=0$ 和 $k=d$ 的情况，此时两种情况各对应一种约束：$A_{i,j}\equiv 0\pmod{2d}$ 和 $A_{i,j}\equiv d\pmod{2d}$（对任意 $i,j$ 都是如此）。则任意一个 $A_{i,j}$ 要满足这两个约束需要的操作次数必然是一个 $x$ 一个 $d-x$，于是 $k=0$ 时的操作次数和 $k=d$ 时的操作次数之和是 $dN^2$，由抽屉原理，其中必有一种选择能使得操作次数 $\le\frac{1}{2}dN^2$。

直接嗯写就行。

```cpp
#include <iostream>

using namespace std;

const int kN = 501;

int n, d, a[kN][kN], b[kN][kN];

int F(int d, int m) { return (d - (m - 1) * (d < 0)) / m; }
bool C(int k) {
  int ans = 0;
  for (int i = 1; i <= n; ++i) {
    for (int j = 1; j <= n; ++j) {
      int _k = k;
      if (!(i + j & 1)) {
        k = d - k;
      }
      int f = F(a[i][j] - k, 2 * d) * (2 * d) + k;
      int c = F(a[i][j] - k + 2 * d - 1, 2 * d) * (2 * d) + k;
      if (a[i][j] - f < c - a[i][j]) {
        ans += a[i][j] - f, b[i][j] = f;
      } else {
        ans += c - a[i][j], b[i][j] = c;
      }
      k = _k;
    }
  }
  if (ans <= n * n * d / 2) {
    for (int i = 1; i <= n; ++i) {
      for (int j = 1; j <= n; ++j) {
        cout << b[i][j] << ' ';
      }
      cout << '\n';
    }
    return 0;
  }
  return 1;
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> d;
  for (int i = 1; i <= n; ++i) {
    for (int j = 1; j <= n; ++j) {
      cin >> a[i][j];
    }
  }
  return C(0) && C(d);
}
```

---

