# AT_joisc2020_a ビルの飾りつけ 4 (Building 4)

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 动态规划优化
- 提供者：洛谷
- 时间限制：1500 ms
- 内存限制：524288 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joisc2020_a

## 题目描述

[problemUrl]: https://atcoder.jp/contests/joisc2020/tasks/joisc2020_a

## 提示

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_joisc2020_a ビルの飾りつけ 4 (Building 4)

- 作者：sly_lsy（UID 2085855）
- 发布时间：2026-11-16 22:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1fbef2ta

### [P6891](https://www.luogu.com.cn/problem/P6891) [JOISC 2020] ビルの飾り付け 4（蓝）

首先朴素 dp，设 $f_{i,j,0/1}$ 表示现在考虑到 $C_i$，放了 $j$ 个 $A$，这个位置放了 $B$ 或 $A$，是否可行。

$f$ 的值域只有 $0$ 和 $1$，这显然是比较浪费的。因此思考把 $j$ 这一维换成值域。需要找些性质。

> 对于 $f_{i,x,0/1}=1$，$x$ 是一段连续的区间。

> **Proof.**
>
> 考虑反证，假设 $f_{i,p,0}=1$，$f_{i,p+1,0}=0$，$f_{i,p+2,0}=1$，代表原来有选了 $p$ 个 $A$ 的可行方案，现在取反了一个位置，不合法，取反了两个位置合法。
>
> 假设取反的两个位置是 $x$ 和 $y$。
>
> - 若 $x$，$y$ 不相邻，由于取反后影响只与相邻位置有关，所以第一步修改 $x$ 或 $y$ 时一定有可行方案。
>   
> - 若相邻，假设先修改了 $x$ 导致后面的 $y$ 不合法，那一定可以先修改 $y$，再修改 $x$，其他情况同理。因此存在第一步修改后有可行方案。
>
> 矛盾。而两个不同的方案一定可以通过若干次取反得到，由于取反有连续性，因此结论得证。

于是可以设 $f_{i,0/1}$ 和 $g_{i,0/1}$ 表示现在考虑到 $C_i$，这个位置放了 $B$ 或 $A$，$A$ 的个数在 $f\sim g$ 之间是合法的。

转移显然。

如果 $n \in [f_{n,0/1},g_{n,0/1}]$ 说明合法。

考虑构造，我们不妨做一个贪心，倒着来，每次贪心地选 $B$，假设当前考虑到 $i$，选了 $cnt$ 个 $A$，那么要求 $1 \sim i$ 中，强制 $C_i$ 选 $B$，剩下能选出 $n-cnt$ 个 $A$，这等价于 $n-cnt \in [f_{i,0},g_{i,0}]$。若不合法只能选 $A$。

复杂度 $O(n)$。

[code](https://atcoder.jp/contests/joisc2020/submissions/80892734)

---

### 题解 2：题解：AT_joisc2020_a ビルの飾りつけ 4 (Building 4)

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2024-12-31 21:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vu8tg5ow

首先考虑下 $O(n^2)$ 咋做，不妨 $dp_{i,j,0/1}$ 表示考虑前 $i$ 个，停在 $a_i,b_i$ 上，选了 $j$ 个 $a_i$ 是否可能。

发现 $dp$ 值只有 $0/1$ 这未免太浪费，不妨设计 $g_{i,0/1}$ 表示 $dp_{i,j,0/1} = 1$ 的 $j$ 构成的集合，打表发现集合一定形如一个区间，这是因为当 $a_{i-1},b_{i-1}$ 都能转移到 $i$ 时，之前转移到 $a_{i-1},b_{i-1}$ 中较小值的点也能转移到较大值，并且贡献差只有 $1$，等于说是把一个区间平移一个后再与自己拼接，故还是一个区间，直接维护区间即可做到 $O(n)$，输出方案倒着推回去即可。


```cpp
// LUOGU_RID: 196731778
#include<bits/stdc++.h>
using namespace std;
const int maxn = 1e6+114;
const int inf = 1e9;
int la[maxn],ra[maxn],lb[maxn],rb[maxn];
int a[maxn],b[maxn];
char ans[maxn];
int n;
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=2*n;i++) cin>>a[i];
    for(int i=1;i<=2*n;i++) cin>>b[i];
    la[1]=ra[1]=1;
    lb[1]=rb[1]=0;
    for(int i=2;i<=2*n;i++){
        la[i]=inf,ra[i]=-inf,lb[i]=inf,rb[i]=-inf;
        if(a[i-1]<=a[i]) la[i]=min(la[i],la[i-1]+1),ra[i]=max(ra[i],ra[i-1]+1);
        if(b[i-1]<=a[i]) la[i]=min(la[i],lb[i-1]+1),ra[i]=max(ra[i],rb[i-1]+1);
        if(a[i-1]<=b[i]) lb[i]=min(lb[i],la[i-1]),rb[i]=max(rb[i],ra[i-1]);
        if(b[i-1]<=b[i]) lb[i]=min(lb[i],lb[i-1]),rb[i]=max(rb[i],rb[i-1]);
    }
    if(la[2*n]<=n&&ra[2*n]>=n){
        char now='a';
        int v=n;
        for(int i=2*n;i>=2;i--){
            ans[i]=now+('A'-'a');
            if(now=='a'){
                v--;
                if(a[i-1]<=a[i]&&la[i-1]<=v&&ra[i-1]>=v){
                    now='a';
                }else{
                    now='b';
                }
            }else{
                if(a[i-1]<=b[i]&&la[i-1]<=v&&ra[i-1]>=v){
                    now='a';
                }else{
                    now='b';
                }
            }
        }
        ans[1]=now+('A'-'a');
        for(int i=1;i<=2*n;i++) cout<<ans[i];
    }else if(lb[2*n]<=n&&rb[2*n]>=n){
        char now='b';
        int v=n;
        for(int i=2*n;i>=2;i--){
            ans[i]=now+('A'-'a');
            if(now=='a'){
                v--;
                if(a[i-1]<=a[i]&&la[i-1]<=v&&ra[i-1]>=v){
                    now='a';
                }else{
                    now='b';
                }
            }else{
                if(a[i-1]<=b[i]&&la[i-1]<=v&&ra[i-1]>=v){
                    now='a';
                }else{
                    now='b';
                }
            }
        }
        ans[1]=now+('A'-'a');
        for(int i=1;i<=2*n;i++) cout<<ans[i];
    }else{
        cout<<-1;
    }
    return 0;
}
```

---

### 题解 3：JOISC2020A 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2023-12-18 08:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vmzys5a7

# JOISC2020A 题解

[Problem Link](https://www.luogu.com.cn/problem/AT_joisc2020_a)

**题目大意**

> 给 $2n$ 个数对 $(a_i,b_i)$，构造一个非降序列 $c_i$ 满足 $\forall 1\le i\le n,c_i\in\{a_i,b_i\}$，且 $c_i=a_i$ 的位置恰好有 $n$ 个。
>
> 数据范围：$n\le 5\times 10^5$。

**思路分析**

考虑 dp，最朴素的设计就是令 $dp_{i,j,0/1}$ 表示 $c_1\sim c_i$  中选了 $j$ 个 $a_i$，且上一个是 $a_i/b_i$ 是否可行。

打表可以发现：每个 $dp_{i,*,0/1}$ 中合法的 $j$ 都是连续的一段，这样就只要记录左右端点 $\mathcal O(1)$ 转移了。

输出方案直接倒序还原即可。

时间复杂度 $\mathcal O(n)$。

**代码呈现**

```cpp
#include<bits/stdc++.h>
using namespace std;
const int MAXN=1e6+5,inf=1e9;
struct Info {
	int l,r;
	Info(int x=inf,int y=-inf): l(x),r(y) {}
	inline friend Info operator +(const Info &u,const Info &v) { return Info(min(u.l,v.l),max(u.r,v.r)); }
	inline bool in(int x) { return l<=x&&x<=r; } 
} dp[MAXN][2];
int n,a[MAXN],b[MAXN];
char o[MAXN];
signed main() {
	scanf("%d",&n),n<<=1;
	for(int i=1;i<=n;++i) scanf("%d",&a[i]);
	for(int i=1;i<=n;++i) scanf("%d",&b[i]);
	dp[1][0]={0,0},dp[1][1]={1,1};
	for(int i=2;i<=n;++i) {
		if(a[i-1]<=a[i]) dp[i][0]=dp[i][0]+dp[i-1][0];
		if(a[i-1]<=b[i]) dp[i][1]=dp[i][1]+dp[i-1][0];
		if(b[i-1]<=b[i]) dp[i][1]=dp[i][1]+dp[i-1][1];
		if(b[i-1]<=a[i]) dp[i][0]=dp[i][0]+dp[i-1][1];
		++dp[i][1].l,++dp[i][1].r;
	}
	if(dp[n][0].in(n/2)||dp[n][1].in(n/2)) {
		for(int i=n,k=0,s;i;--i) {
			if((i==n||a[i]<=(s?b[i+1]:a[i+1]))&&dp[i][0].in(n/2-k)) s=0;
			else s=1,++k;
			o[i]="AB"[s];
		}
		for(int i=1;i<=n;++i) printf("%c",o[i]);
		puts("");
	} else puts("-1");
	return 0;
}
```

---

### 题解 4：题解：AT_joisc2020_a ビルの飾りつけ 4 (Building 4)

- 作者：my_dream666（UID 1636464）
- 发布时间：2026-11-04 18:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6eb97vzm

## 前言

[题目传送门](https://www.luogu.com.cn/problem/AT_joisc2020_a)，[双倍经验](https://www.luogu.com.cn/problem/P6891)，[AtCoder 题目传送门](https://atcoder.jp/contests/joisc2020/tasks/joisc2020_a)。

## 做法

第一眼构造，但决策非常多，也没啥好的性质，因此贪心构造大概率行不通。考虑 DP。

令 $f_{i,j,0/1}$ 表示前 $i$ 个，有 $j$ 个 $A$ 选取，$i-j$ 个 $B$ 选取，$C_i$ 选了 $A_i/B_i$ 是否可行。转移是简单的，时间复杂度为 $\mathcal O(n^2)$。

状态是 $0/1$ 的，可以用 bitset 整体转移，时间复杂度为 $\mathcal O\left(\frac{n^2}{\omega}\right)$，不太能过去。为了输出方案，不能滚动，空间也爆了。

这时通过打表可以发现结论：**$f_{i,0/1}=1$ 在 $j$ 上是一段连续区间。**

:::success[证明]

转移时最多是 $f_{i,0}$ 与 $f_{i,1}$ 并起来，而且 $f_{i+1,0}$ 还需要向右移 $1$ 位。考虑归纳证明，初始时 $f_{1,1,0}=1,f_{1,0,0}=1$，成立。

可以先证明 $f_{i,0}$ 位移前，$f_{i,0},f_{i,1}$ 有交，这样向右移动 $1$ 位后，它们并起来一定还是一个区间。

建图分讨一下，令 $a_i,b_i$ 为 $x,y$，$a_{i+1},b_{i+1}$ 为 $u,v$，$f_x$ 与 $f_y$ 的 $1$ 的区间并起来仍然是一段区间，现证明 $f_u$ 与 $f_v$ 也有交，本质上只有 $4$ 种情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/10u77850.webp)

- $x\le y\le u\le v$，$f_u\gets f_x\operatorname{or}f_{y}$，$f_v\gets f_x\operatorname{or}f_{y}$，它们一模一样，显然有交。

- $x\le u\le y\le v$，$f_u\gets f_x$，$f_v\gets f_x\operatorname{or}f_{y}$，因为 $f_u,f_v$ 均有 $f_x$，故它们也有交。

- $x\le u\le v\le y$，$f_u\gets f_x$，$f_v\gets f_x$，也显然成立。

- 此情况无解。

综上 $f_{u},f_{v}$ 有交，其中一个向右移动 $1$ 位后，它们并起来仍然是一段区间。值得说明的是，有空区间的情况也成立。（可以自己讨论证明一下）

:::

证毕。那么可以对状态进行优化了，令 $f_{i,0/1}$ 表示 $j$ 为 $1$ 的区间。转移时，类似 bitset 的并，拓展左右端点即可。这里就不详细写了。

时间复杂度为 $\mathcal O(n)$，输出方案倒着做即可。

:::info[code]

```cpp
#include<cstdio>
#include<utility>
#include<algorithm>
# define F first
# define S second
# define pii pair <int,int>
using namespace std;
const int N=1e6+10;
const int inf=0x3f3f3f3f;

int a[N],b[N];
pii f[N][2];
char s[N];

void read(){}
template <typename T,typename ...Args>
void read(T &x,Args &...args)
{
    x=0;  char ch=getchar();
    while(ch<'0'||ch>'9') ch=getchar();
    while(ch>='0'&&ch<='9') {x=x*10+ch-'0';  ch=getchar();}
    read(args...);
}

int main()
{
    int n;  read(n);  n<<=1;
    for(int i=1;i<=n;i++) read(a[i]);
    for(int i=1;i<=n;i++) read(b[i]),f[i][0]=f[i][1]={inf,-inf};
    f[1][0]={1,1};  f[1][1]={0,0};
    for(int i=2;i<=n;i++)
    {
        if(a[i]>=a[i-1]&&a[i]>=b[i-1])
        {
            f[i][0].F=min(f[i-1][0].F,f[i-1][1].F);
            f[i][0].S=max(f[i-1][0].S,f[i-1][1].S);
        }
        else if(a[i]>=a[i-1]) f[i][0]=f[i-1][0];
        else if(a[i]>=b[i-1]) f[i][0]=f[i-1][1];
        if(b[i]>=a[i-1]&&b[i]>=b[i-1])
        {
            f[i][1].F=min(f[i-1][0].F,f[i-1][1].F);
            f[i][1].S=max(f[i-1][0].S,f[i-1][1].S);
        }
        else if(b[i]>=a[i-1]) f[i][1]=f[i-1][0];
        else if(b[i]>=b[i-1]) f[i][1]=f[i-1][1];
        f[i][0].F++;  f[i][0].S++;
    }
    int opt,x=n>>1;
    if((f[n][0].F>x||f[n][0].S<x)&&(f[n][1].F>x||f[n][1].S<x)) return puts("-1"),0;
    if(f[n][0].F<=x&&f[n][0].S>=x) s[n]='A',opt=0;
    else s[n]='B',opt=1;
    for(int i=n;i>1;i--)
    {
        if(!opt)
        {
            if(a[i-1]<=a[i]&&f[i-1][0].F+1<=x&&f[i-1][0].S+1>=x) s[i-1]='A',x--;
            else s[i-1]='B',opt=1,x--;
        }
        else
        {
            if(b[i-1]<=b[i]&&f[i-1][1].F<=x&&f[i-1][1].S>=x) s[i-1]='B';
            else s[i-1]='A',opt=0;
        }
    }
    for(int i=1;i<=n;i++) putchar(s[i]);
    return 0;
}
```

:::

### 方法二

其实有构造做法，还是根据那个图分析，探究每一种关系的作用，用第一种分段，也可以得出上面的结论，就可以从前往后直接构造。这里直接放题解链接：[题解一](https://www.luogu.com.cn/article/peae42yx)，[题解二](https://www.luogu.com.cn/article/4dv51wzm)。

---

### 题解 5：题解：AT_joisc2020_a ビルの飾りつけ 4 (Building 4)

- 作者：TP2010（UID 1636468）
- 发布时间：2026-11-04 16:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h4a30wif

记 $f(i,j,0/1)$ 表示前 $i$ 位，$B$ 选了 $j$ 个，最后一个是什么。

然后，转移如果考虑下一个选 $A$，那么就看哪边可以转移过去，如果可以转移就做移位或。

时空复杂度 $O(\frac{n^2}{w})$。

---

需要一点性质。

可以看到这种朴素的转移基本没有了优化的空间，我们可以考虑去寻找更加高效的存储方法。

可以知道，我们要做的是移位和取并集这两种操作，如果是集合的话，bitset 来存储已经足够优秀了。

注意到，如果我们可以证明 bitset 中的有效值是连续的话，就可以转为区间来存储。同时区间的并和移位是非常好做的。

比赛可以用暴力打表。接下来可以考虑证明：

- 首先初始状态是有效值为 $f_0=\{0\},f_1=\{0\}$。

- 接着，下一步就是 $f'_0,f'_1$ 可能会根据情况来看是否要或上 $f_0,f_1$。

- $f'_0$ 可能会或上 $f_0$，也可能或上 $f_1$。

- $f'_1$ 可能会或上 $f_0+1$，也可能或上 $f_1+1$。

- 如果出现了不连续的情况，应该是一个位置或上了 $\min\{f_0\}>\max\{f_1\}+1$ 或 $\min\{f_1\}>\max\{f_0\}+1$。不妨是后者。

- 此时就说明 $f_0,f_1$，在上一步中出现较大差异。我们不妨设这是第一次出现较大差异的情况
  
- 然后，上一次最劣是 $\min\{f_1\}=\max\{f_0\}+1$。然后接下来如果 $f'_0$ 只能得到 $f_0$，$f'_1$ 只能得到 $f_1$，此时就出现了中间的空缺。

- 其实只有这种情况会拉大差距。然而可以发现这种情况下是 $B_{i-1}>A_i\ge A_{i-1}>B_i\ge B_{i-1}$，矛盾。得证。

这样即可线性解决。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define SIZIO (1<<20)
#define l first
#define r second
#define pii pair<int,int>
#define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
char buf[SIZIO+1],*rp1,*rp2;
inline int read(){
    int d=0,f=0;char ch=gc();
    while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
    while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
    return f?-d:d;
}
const int N=1000005,mod=1e9+7;
int n,a[N],b[N];
pii f[N][2],g[N][2];
inline pii get(pii a,pii b){
    if (a.r>=1e9) return b;
    if (b.r>=1e9) return a;
    return {min(a.l,b.l),max(a.r,b.r)};
}
inline pii operator ++(pii a){return {a.l+1,a.r+1};}
inline bool in(pii a,int x) {return a.l<=x&&x<=a.r;}
void print(int i,int j,int o){
    if (i==0) return ;
    if (in(g[i][o],j)) print(i-1,j-o,0);
    else print(i-1,j-o,1);
    putchar("AB"[o]);
}
signed main(){
    n=read();
    for (int i=1;i<=n*2;i++) a[i]=read();
    for (int i=1;i<=n*2;i++) b[i]=read();
    f[0][0]=f[0][1]={0,0};
    for (int i=1;i<=n*2;i++){
        f[i][0]=f[i][1]={1e9,1e9},g[i][0]=g[i][1]={1e9,1e9};
        if (a[i]>=a[i-1]) f[i][0]=get(f[i][0],f[i-1][0]),g[i][0]=f[i-1][0];
        if (a[i]>=b[i-1]) f[i][0]=get(f[i][0],f[i-1][1]);
        if (b[i]>=a[i-1]) f[i][1]=get(f[i][1],++f[i-1][0]),g[i][1]=++f[i-1][0];
        if (b[i]>=b[i-1]) f[i][1]=get(f[i][1],++f[i-1][1]);
    }
    if (in(f[n*2][0],n)) print(n*2,n,0);
    else if (in(f[n*2][1],n)) print(n*2,n,1);
    else puts("-1");
    return 0;
}
```
:::

---

### 题解 6：AT_joisc2020_a 题解

- 作者：DerrickLo（UID 366171）
- 发布时间：2024-01-16 21:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n1io2xki

容易想到一个 $O(n^2)$ 的暴力 DP。

用 $dp_{i,j,0/1}$ 表示前 $i$ 个数中选了 $j$ 个 $a$ 中的数，第 $i$ 个数选择 $a$ 还是 $b$ 中的数，转移很好转。

然后我们发现满足 $dp_{i,j,0/1}=1$ 的 $j$ 是一段区间，那么我们可以用 $dp_{i,0/1}$ 表示第 $i$ 个数选择 $a$ 中的数还是 $b$ 中的数，选择 $a$ 中的数的个数所在的区间，然后转移就把区间合并一下就可以了。

求操作序列可以把 DP 过程倒序做一下就行了。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,a[1000005],b[1000005];
vector<int>ans;
struct segment{
	int l,r;
	friend segment operator+(const segment&a,const segment&b){
		return {min(a.l,b.l),max(a.r,b.r)};
	}
	friend void operator+=(segment&a,const segment&b){
		a=a+b;
	}
}f[1000005][2];
signed main(){
	cin>>n;
	for(int i=1;i<=2*n;i++)cin>>a[i];
	for(int i=1;i<=2*n;i++)cin>>b[i];
	for(int i=1;i<=2*n;i++)f[i][0]=f[i][1]={1000000000000000000ll,-1000000000000000000ll};
	f[1][0]={1,1},f[1][1]={0,0};
	for(int i=2;i<=2*n;i++){
		if(a[i-1]<=a[i])f[i][0]+=f[i-1][0];
		if(b[i-1]<=a[i])f[i][0]+=f[i-1][1];
		if(a[i-1]<=b[i])f[i][1]+=f[i-1][0];
		if(b[i-1]<=b[i])f[i][1]+=f[i-1][1];
		f[i][0].l++,f[i][0].r++;
	}
	if(f[2*n][0].l<=n&&f[2*n][0].r>=n){
		int flag=0,hv=n;
		for(int i=2*n;i;i--){
			ans.emplace_back(flag);
			if(flag==0){
				if(a[i-1]<=a[i]&&f[i-1][0].l<=hv-1&&f[i-1][0].r>=hv-1){
					hv--;
					continue;
				}
				if(b[i-1]<=a[i]&&f[i-1][1].l<=hv-1&&f[i-1][1].r>=hv-1){
					hv--,flag=1;
					continue;
				}
			}
			else{
				if(a[i-1]<=b[i]&&f[i-1][0].l<=hv&&f[i-1][0].r>=hv){
					flag=0;
					continue;
				}
			}
		}
		reverse(ans.begin(),ans.end());
		for(int v:ans)cout<<((v==0)?"A":"B");
		return 0;
	}
	if(f[2*n][1].l<=n&&f[2*n][1].r>=n){
		int flag=1,hv=n;
		for(int i=2*n;i;i--){
			ans.emplace_back(flag);
			if(flag==0){
				if(a[i-1]<=a[i]&&f[i-1][0].l<=hv-1&&f[i-1][0].r>=hv-1){
					hv--;
					continue;
				}
				if(b[i-1]<=a[i]&&f[i-1][1].l<=hv-1&&f[i-1][1].r>=hv-1){
					hv--,flag=1;
					continue;
				}
			}
			else{
				if(a[i-1]<=b[i]&&f[i-1][0].l<=hv&&f[i-1][0].r>=hv){
					flag=0;
					continue;
				}
			}
		}
		reverse(ans.begin(),ans.end());
		for(int v:ans)cout<<((v==0)?"A":"B");
		return 0;
	}
	cout<<-1;
	return 0;
}
```

---

### 题解 7：题解 「JOISC 2020 Day1」建筑装饰 4

- 作者：SentoAyaka（UID 89667）
- 发布时间：2023-11-03 17:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oyduzofb

考虑朴素 dp，设 $f_{i,j,0/1}$ 表示到 $i$，选了 $j$ 个 $A$，当前是 $A/B$ 时是否合法。复杂度 $O(n^2)$。

考虑这个转移的性质，大胆猜测对于 $(i,0/1)$，合法的 $j$ 是一段连续区间。通过打表不难验证。

直接设 $f_{i,0/1}$ 表示合法 $j$ 的区间，转移就是区间合并。复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define int ll
#define ll long long
#define db double
#define MP make_pair
#define vec vector<int>
#define pii pair<int,int>
#define pb emplace_back
#define l first
#define r second
#define ls k<<1
#define rs k<<1|1
#define CLK (double)clock()/CLOCKS_PER_SEC
using namespace std;
mt19937 rnd(time(0));
int read(){
    int x=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
    while(c>='0'&&c<='9'){x=x*10+c-'0';c=getchar();}
    return x*f;
}
void write(int x){
    if(x<0){putchar('-');write(-x);}
    else {
        if(x>9)write(x/10);
        putchar(x%10+'0');
    }
}
const int N=1e6+5,inf=1e18;
int n,m,a[N],b[N],ans[N];pii f[N][2];
void upd(pii &x,pii y){
    x.l=min(x.l,y.l),x.r=max(x.r,y.r);
}
void MAIN(){
    n=read(),m=n*2;a[m+1]=b[m+1]=inf;
    for(int i=1;i<=m;i++)a[i]=read();
    for(int i=1;i<=m;i++)b[i]=read();
    for(int i=1;i<=m;i++){
        f[i][0]=f[i][1]=MP(inf,-inf);
        if(a[i-1]<=a[i])upd(f[i][0],f[i-1][0]);
        if(b[i-1]<=a[i])upd(f[i][0],f[i-1][1]);
        if(a[i-1]<=b[i])upd(f[i][1],f[i-1][0]);
        if(b[i-1]<=b[i])upd(f[i][1],f[i-1][1]);
        f[i][0].l++,f[i][0].r++;
    }
    if(n<min(f[m][0].l,f[m][1].l)||n>max(f[m][0].r,f[m][1].r))
        return puts("-1"),void();
    for(int i=m,flg=0;i>=1;i--){
        flg=(b[i]<=(flg?b[i+1]:a[i+1]))&&(n>=f[i][1].l&&n<=f[i][1].r);
        ans[i]=flg,n-=!flg;
    }
    for(int i=1;i<=m;i++)putchar('A'+ans[i]);
}
signed main(){
    // freopen("read.in","r",stdin);
    // freopen("write.out","w",stdout);
    int T=1;while(T--)MAIN();
    // printf("\nTIME:%lf\n",CLK);
    return 0;
}
```

---

