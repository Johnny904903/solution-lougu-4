# AT_arc201_a [ARC201A] CatCoder Double Contest

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 二分, 反悔贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc201_a

## 题目描述

> 此问题与同场比赛 F 部分相同。

$2222$ 年，CatCoder 将要举办比赛 CatCoder Double Contest（简称 C2C）。

有 $N$ 名出题人给出了问题草案，问题草案被分为三个难度级别：困难，中等和简单。第 $i$ 名出题人给出了 $A_i$ 个困难级别的草案、$B_i$ 个中等级别的草案和 $C_i$ 个简单级别的草案。

每一场 C2C 要包含两个级别，Div.1 和 Div.2。两者使用的问题草案如下：
- Div.1：同一个出题人的一个困难草案和一个中等草案。
- Div.2：同一个出题人的一个中等草案和一个简单草案。

同一场 C2C 的 Div.1 和 Div.2 的出题人不需要是同一个人。一个问题草案只能被一场 C2C 的一个级别使用。

问最多能举办多少场 C2C。

多组数据。

## 输入格式

多组数据。第一行一个整数 $T(1\le T\le 10^5)$，表示数据组数。

对于每组数据，第一行一个整数 $N(1\le N\le 2\times 10^5)$。\
接下来 $N$ 行，每行三个整数 $A_i,B_i,C_i(1\le A_i,B_i,C_i\le 10^9)$。

保证单个测试点内 $\sum N \le 2\times 10^5$。

## 输出格式

对于每组数据，输出一行一个整数表示答案。

## 样例

### 样例输入 #1

```text
5
2
3 1 4
1 5 3
1
1 1 1
3
5 7 5
1 11 99
3 1 2
5
1000000000 1000000000 1000000000
1000000000 1000000000 1000000000
1000000000 1000000000 1000000000
1000000000 1000000000 1000000000
1000000000 1000000000 1000000000
6
835549144 866512240 105679868
473233032 625162103 823002638
125467290 37501686 380787083
8043910 721085797 254272563
97327826 744196952 18713225
978152989 90127986 33086297
```

### 样例输出 #1

```text
2
0
7
2500000000
998830769
```

## 提示

**样例解释**

对于第一组数据，C2C 可以举办最多 $2$ 场，使用的草案如下：
||Div.1|Div.2|
|:-:|:-:|:-:|
|第一场|第一位出题人的困难和中等草案|第二位出题人中等难和简单草案|
|第二场|第二位出题人的困难和中等草案|第二位出题人中等难和简单草案|

By @[chenxi2009](/user/1020063)

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc201_a [ARC201A] CatCoder Double Contest

- 作者：OneWan（UID 621382）
- 发布时间：2025-06-23 10:13
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/wqo8fmhg

# 简要题意
$n$ 个人，第 $i$ 个人有三种属性值分别为 $a_i,b_i,c_i$。每个人可以花费一个 $a$ 和一个 $b$ 产生一个 $A$，或花费一个 $b$ 和一个 $c$ 产生一个 $B$，令 $cnt_A,cnt_B$ 分别为这 $n$ 个人产生的 $A$ 的数量和 $B$ 的数量，求 $\min(cnt_A,cnt_B)$ 的最大值。
# 题解
首先要知道减少一个 $A$ 最多增加一个 $B$。所以可以先使 $A$ 的数量最大，最后通过减少 $A$ 来增加 $B$，使得 $\min(cnt_A,cnt_B)$ 尽可能大。

先将每个人处理一遍，使得 $cnt_A$ 最大。

当 $b_i\ge a_i+c_i$ 时，直接加给 $cnt_A$ 和 $cnt_B$ 即可。

当 $b_i< a_i+c_i$ 时，$b_i$ 优先与 $a_i$ 组合，再与 $c_i$ 组合，设 $k_1=\min(a_i,b_i),k_2=\min(b_i-k_1,c_i)$ 这里需要注意的是对于每个人，减少 $A$ 增加 $B$ 的次数最多为$\min(k_1,c_i-k_2)$。

处理完后，当 $cnt_A \le cnt_B$ 时，减少 $A$ 增加 $B$ 不会使答案更优，故直接输出 $\min(cnt_A,cnt_B)$。

当 $cnt_A > cnt_B$ 时，可以通过减少 $A$ 增加 $B$ 来使答案更优，令 $sum$ 为减少 $A$ 增加 $B$ 的最多次数，则

$$
ans=\left\{\begin{aligned}
&\frac{cnt_A+cntB}{2}&&cnt_A-sum\le cnt_B+sum\\
&\min(cnt_A-sum,cntB+sum)&&else
\end{aligned}
\right.$$

# 代码
```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
const int N = 200005;
int a[N], b[N], c[N];

void solve() {
	int n;
	cin >> n;
	for (int i = 1 ; i <= n ; i++) {
		cin >> a[i] >> b[i] >> c[i];
	}
	i64 cnt_x = 0, cnt_y = 0, sum = 0;
	for (int i = 1 ; i <= n ; i++) {
		if (b[i] >= a[i] + c[i]) {
			cnt_x += a[i];
			cnt_y += c[i];
			a[i] = b[i] = c[i] = 0;
			continue;
		}
		int k1 = min(a[i], b[i]);
		cnt_x += k1;
		a[i] -= k1;
		b[i] -= k1;
		int k2 = min(c[i], b[i]);
		cnt_y += k2;
		c[i] -= k2;
		b[i] -= k2;
		c[i] = min(c[i], k1);
		sum += c[i];
	}
	if (cnt_x > cnt_y) {
		if (cnt_x - sum <= cnt_y + sum) {
			cnt_x = cnt_y = (cnt_x + cnt_y) / 2;
		} else {
			cnt_x -= sum;
			cnt_y += sum;
		}
	}
	cout << min(cnt_x, cnt_y) << "\n";
}  

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
	int T = 1;
	cin >> T;
	while (T--) {
		solve();
	}
	return 0;
}
```

---

### 题解 2：题解：AT_arc201_a [ARC201A] CatCoder Double Contest

- 作者：Zhjyp_ran（UID 1814356）
- 发布时间：2026-11-25 11:32
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/kqkn4yg4

# CatCoder Double Contest
对于这个题放在我们的要做题单里，我甚至认为这是一个非常难的题目。但仔细一看，~~哎呀我去，好像是个小贪心~~，特写此题解。

## 题意理解
题意还是比较明了的，即我们按原题目中的变量来看，有困难题目 $A_i$，较难题目 $B_i$，和简单的题目 $C_i$。出题目共有两场，分为 Div1 和 Div2。而两场分别需要一个 $A_i$，一个 $C_i$，还有两个 $B_i$。不难从这里想到：$B_i$ 即为我们题目中**关键的限定条件**。接着再通过一系列贪心计数，算出最多能办多少场这个 C2C 比赛，即怎么分配出题人的题目用量使得 Div1 和 Div2 基本可以同时取到最大。

## 贪心过程
对于贪心，我们不妨设给第 $i$ 个人安排 $x_i$ 场 Div1 和 $y_i$ 场Div2，则我们可以推导出以下三个基本公式：
- $x_i\le A_i$
- $y_i\le C_i$
- $(x_i+y_i)\le B_i$   

那么通过移项，我们可以得到 $y_i\le (B_i-x_i)$，自此，我们便可以分析出：$y_i$ 的大小受到两个值的影响，一个是 $C_i$ 的大小（总不可能需要的难题比有的难题还多），一个就是 Div1 的数量。不难看出，在 $x_i>B_i-C_i$ 时，Div1 每多一场，Div2 就会少一场。由此，我们推导出以下通项：   
$$y_i^{\max}=\min(C_i,B_i-x_i)$$   
接下来，我们更深一步进行推导。我们假设 Div2 共有 $d_2$ 场，Div1 共有 $d_1$ 场。显然的，$d_2$ 为 $y_i$ 的和。特别地，我们先令 $x_i=0$，即只办 Div2 时最多能办几场。则此时有：
$$d_2=\sum_i\min(B_i,C_i)$$   
然后，我们可以分几部分来看怎么处理。作者这里想法就是顺着来，在 $d_2$ 总数保持不变的情况下，我还能再开几个 $d_1$。自然的，这个 $d_1$ 能开得越多越好，因为他不会消耗我们所要开的 $d_2$ 的数量。   
那么回到这个公式 $y_i^{\max}=\min(C_i,B_i-x_i)$，当 $x_i\le (B_i-C_i)$ 的时候，最小值恒为 $C_i$，与 $x_i$ 无关，那么这就满足了我们既要 $d_2$ 不变，也要 $d_1$ 尽可能开的多的需求。形式化的，我们所能不耗费 $d_2$ 数量情况下的 $d_1$ 量记为 $d_1^{free}$，则有
$$ d_1^{free}=\sum_i\min(A_i,\max(0,B_i-C_i))$$   
假设我们一共举办了 $t$ 场 C2C 比赛，那么在办前 $\min(t,d_1^{free})$ 个时，对于 $d_2$ 的数量是没有影响的。而对于超出的 $\max(0,t-d_1^{free})$ 个，每个会使得 $d_2--$，则剩余可举办的 Div2 总数为 $d_2-\max(0,t-d_1^{free})$。   
而对于 Div2 的举办，每举办一场 C2C，就必须有一场 Div1 和 Div2 同时举办。不难推断出，$d_2\ge t$。因此，我们有以下推导式子：
$$[d_2-\max(0,t-d_1^{free})]\ge t\quad\Longrightarrow\quad t\le\dfrac{d_2+d_1^{free}}{2}$$   
在以上推到完成之后，整理一下，那么 $t$ 就满足以下主要式子：
$$ans=\min\left(d_1,d_2,\left\lfloor\frac{d_2+d_1^{free}}{2}\right\rfloor\right)$$   
那么推导到这里就基本完成了。接下来就是 Code 时间了~   
### 警示后人
十年（）一场空，不开（）见祖宗。
## 完整代码
:::success[AC Code]
```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <cstring>
#include <cmath>
#include <vector>

using namespace std;
typedef long long ll;

void solve(){
    int n;
    cin>>n;
    ll d1=0,d2=0,f=0;
    for(int i=0;i<n;i++){
        ll a,b,c;
        cin>>a>>b>>c;
        d1+=min(a,b);
        d2+=min(b,c);
        if(b>c) f+=min(a,b-c);
    }
    cout<<min({d1,d2,(d2+f)/2})<<"\n";
}

int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    int T;
    cin>>T;
    
    while(T--)
        solve();

    return 0;
}
```
:::
完结撒花！！！

---

### 题解 3：题解：AT_arc201_a [ARC201A] CatCoder Double Contest

- 作者：cike_bilibili（UID 878769）
- 发布时间：2025-06-23 15:19
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/iobjhrht

魔怔网络流。

首先我们发现无论是 div1 还是 div2，我们都需要用到 Medium 难度的题，所以我们可以想到把每个人的 Medium 拿出来建个点，从源点向它们连上权值为题目数的边，表示每个人最多能用几个 Medium。

然后我们把 div1 和 div2 比赛当作节点，从每个人的 Medium 节点分别向 div1 和 div2 连上 Hard 题目数和 Easy 题目数的边，由于 div1 和 div2 的场数要相同，二分答案即可，将 div1 和 div2 向汇点连权值为 mid 的边，判断是否满流即可。

因为网络流的时间复杂度是玄学的，而这张图又比较简单，所以可以通过。


```cpp
#include <bits/stdc++.h>
#define ll long long
#define ull unsigned long long
using namespace std;
inline int read(){
    int ans=0,w=1;
    char ch=getchar();
    while(ch<48||ch>57){
       if(ch=='-')w=-1;
       ch=getchar();
    }
    while(ch>=48&&ch<=57){
       ans=(ans<<1)+(ans<<3)+ch-48;
       ch=getchar();
    }
    return w*ans;
}
int T;
int n;
int a[200005],b[200005],c[200005];
int ia[200005],ib[200005],ic[200005];
int s,t,V,tim;
struct edge{
    int to;
    int next;
    ll w;
}ed[3000005];
int cnt=1;
int h[200005];
void add(int x,int y,ll w){
    ed[++cnt]={y,h[x],w};
    h[x]=cnt;
    ed[++cnt]={x,h[y],0};
    h[y]=cnt;
}
int gap[200005];
int dep[200005],now[200005];
int vis[200005];
void bfs(){
    for(int i=0;i<=tim;i++)gap[i]=vis[i]=0,dep[i]=1e9;
    vis[t]=1;
    gap[1]=1;
    dep[t]=1;
    queue<int>q;
    q.push(t);
    while(q.size()){
        int u=q.front();
        q.pop();
        for(int i=h[u];i;i=ed[i].next){
            int v=ed[i].to;
            if(vis[v])continue;
            dep[v]=dep[u]+1;
            gap[dep[v]]++;
            q.push(v);
            vis[v]=1;
        }
    }
}
ll dfs(int x,ll f){
    // cerr<<x<<' '<<f<<'\n';
    if(x==t){
        return f;
    }
    ll hv=0;
    for(int i=now[x];i;i=ed[i].next){
        now[x]=i;
        int v=ed[i].to;
        if(ed[i].w&&dep[v]==dep[x]-1){
            int nxt=dfs(v,min(f-hv,ed[i].w));
            if(nxt){
                hv+=nxt,ed[i^1].w+=nxt;
                ed[i].w-=nxt;
            }
            if(hv==f)return hv;
        }
    }
    gap[dep[x]]--;
    if(!gap[dep[x]])dep[s]=V+1;
    dep[x]++;
    gap[dep[x]]++;
    return hv;
}
ll ISAP(){
    ll ans=0;
    bfs();
    // cerr<<"*** "<<dep[s]<<'\n';
    while(dep[s]<=V){
        for(int i=0;i<=tim;i++)now[i]=h[i];
        ans+=dfs(s,1e18);
    }
    return ans;
}
signed main(){
    T=read();
    while(T--){
        n=read();
        for(int i=1;i<=n;i++)a[i]=read(),b[i]=read(),c[i]=read();
        s=0;
        for(int i=1;i<=n;i++)ib[i]=++tim;
        int d1=++tim,d2=++tim;
        t=++tim;
        V=tim+1;
        ll L=1,R=2e14;
        ll ans=0;
        while(L<=R){
            ll mid=L+R>>1;
            for(int i=0;i<=tim;i++)h[i]=0;
            cnt=1;
            for(int i=1;i<=n;i++)add(s,ib[i],b[i]),add(ib[i],d1,a[i]),add(ib[i],d2,c[i]);
            add(d1,t,mid),add(d2,t,mid);
            ll res=ISAP();
            // cout<<res<<'\n';
            if(res!=2*mid)R=mid-1;
            else ans=mid,L=mid+1;
        }
        cout<<ans<<'\n';
        tim=0;
    }
    return 0;
}
```

---

### 题解 4：顺手的事

- 作者：basince（UID 342322）
- 发布时间：2025-06-23 22:09
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/8t2r1t49

设 $x_i$ 表示第 $i$ 个人在提供 $i$ 道 Div.1 的情况下最多能提供多少道 Div.2（明显不优的情况忽略不计）。这 $x_i$ 其实就是一个 $i$ 的一次函数，且都是斜率为 $-1$ 的。

那把这些直线闵可夫斯基和一下还是一条直线，在这条直线下的 $(x,y)$ 都是能取到的。

简单归纳一下答案就是 $\min(\sum \min(a_i,b_i),\sum \min(b_i,c_i),\frac{\sum \min(b_i,a_i+c_i)}{2})$。

```cpp
int main(){
	scanf("%d",&T);
	while(T--){
		scanf("%d",&n);
		rll a=0,b=0,c=0;
		fo(i,1,n){
			ri x,y,z;scanf("%d%d%d",&x,&y,&z);
			x=min(x,y);z=min(y,z);
			a+=x;b+=z;c+=min(x+z,y);
		}
		printf("%lld\n",min({a,b,c/2}));
	}
}
```

---

### 题解 5：题解：AT_arc201_a [ARC201A] CatCoder Double Contest

- 作者：xyvsvg（UID 807950）
- 发布时间：2025-06-24 17:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nupv8l10

提供一个不需要过度思考的二分做法。

首先，如果 $B_i> C_i$，则记录 $d_i=\min(A_i,B_i-C_i)$，即这部分贡献只能给 $A$，然后分别让 $B_i$，$C_i$ 减去 $d_i$。

考虑二分答案 $k$，我们先尽可能让 $A_i$ 满足 $k$ 的限制，然后再最大化 $B_i$，最后检查是否合法即可。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
typedef array<int,3> A;
typedef long long ll;
void solve()
{
    int n;
    cin>>n;
    vector<A>a(n);
    ll al=0;
    for(auto&[x,y,z]:a)
    {
        cin>>x>>y>>z;
        if(z<y)
        {
            int d=min(x,y-z);
            al+=d;
            y=z;
            x-=d;
        }
    }
    auto chk=[&](ll k)
    {
        ll d=k;
        k=max(0LL,k-al);
        for(auto[x,y,z]:a)
        {
            if(k)
            {
                int p=min({k,1LL*x,1LL*y});
                k-=p;
                y-=p;
            }
            d-=min({1LL*y,1LL*z,d});
        }
        return !k&&!d;
    };
    ll l=0,r=0x3f3f3f3f3f3f3f3f;
    while(l+1<r)
    {
        auto mid=l+r>>1;
        if(chk(mid))
            l=mid;
        else
            r=mid;
    }
    cout<<l<<endl;
}
signed main()
{
    int t;
    cin>>t;
    while(t--)
        solve();
    return 0;
}

```

---

### 题解 6：题解：AT_arc201_a [ARC201A] CatCoder Double Contest

- 作者：Qfaiser（UID 1112689）
- 发布时间：2026-09-05 12:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/095iebgi

## solution

贪心完再调整的策略。

对于每个出题人先出满 div.1，记最多共有 $d_1$ 个 div.1，剩下能组 $d_2$ 个 div.2，记最多能将 $t$ 个 div.1 转成 div.2。
* $d_1\le d_2$，调整显然更劣，答案 $d_1$。
* $d_1-t<d_2+t$，可以调整至均值，答案 $\lfloor \frac{d_1+d_2}2\rfloor$。
* $d_1-t\ge d_2+t$，$t$ 个 div.1 全转 div.2，答案 $d_2+t$。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int T, n, ans;
void sol () {
	cin >> n;
	int D1=0, D2=0, t=0;
	for (int i=1, a, b, c; i<=n; ++i) {
		cin >> a >> b >> c;
		int d1=min(a, b), d2=min(b-d1, c);
		t+=min(d1, c-d2), D1+=d1, D2+=d2;
	}
	if (D1<=D2) ans=D1;
	else if (D1-t<D2+t) ans=(D1+D2)/2;
	else ans=D2+t;
	cout << ans << '\n';
}
signed main () {
	for (cin >> T; T--; sol()); 
	return 0;
}
```

---

### 题解 7：题解：AT_arc201_a [ARC201A] CatCoder Double Contest

- 作者：Engulf（UID 482728）
- 发布时间：2026-08-04 18:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vn8llxaz

记两种组合为 $A, B$。分别先取满，优先给 $A$，再算最多能把几个 $A$ 变成 $B$，不妨记作 $k$ 个。

如果 $A\le B$ 不用变；如果 $A-k\le B + k$ 可以取得均值 $\left\lfloor\dfrac{A+B}{2}\right\rfloor$；否则就是 $B+k$。

$\Theta(n).$

:::success[实现]
```cpp line-numbers
#include <bits/stdc++.h>

using namespace std;

#ifdef ONLINE_JUDGE
#define debug(...) 0
#else
#define debug(...) fprintf(stderr, __VA_ARGS__), fflush(stderr)
#endif

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int tt; cin >> tt;
    while (tt--) {
        int n; cin >> n;
        vector<vector<int>> a(n, vector<int>(3));
        for (auto &v: a) for (auto &x: v) cin >> x;

        long long x = 0, y = 0;
        long long yoyuu = 0;

        for (int i = 0; i < n; i++) {
            if (a[i][1] >= a[i][0] + a[i][2]) {
                x += a[i][0];
                y += a[i][2];
                continue;
            }
            int d = min(a[i][0], a[i][1]);
            x += d;
            a[i][0] -= d, a[i][1] -= d;
            int c = min(a[i][1], a[i][2]);
            y += c;
            yoyuu += min(d, a[i][2] - c);
        }

        // debug("x = %lld, y = %lld, yoyuu = %lld\n", x, y, yoyuu);

        if (x <= y) cout << x << "\n";
        else if (x - yoyuu <= y + yoyuu) cout << (x + y >> 1) << "\n";
        else cout << y + yoyuu << "\n";
    }
    return 0;
}
```

---

### 题解 8：AT_arc201_a 题解

- 作者：wangzeqin2008（UID 676839）
- 发布时间：2025-08-29 16:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/02uwv127

## 题面


有 $n$ 名出题人，第$i$名出题人提交了 $a_i$ 个困难题、$b_i$ 个中等题、$c_i$个简单题。

每场比赛包含两组：    
困难组使用同一出题人的 $1$ 个困难题和 $1$ 个中等题    
简单组使用同一出题人的 $1$ 个中等题和 $1$ 个简单题

每题只能用一次。


求最多能举办多少场比赛。

$n\le 2\times 10^5$



## 题解


要求的是最值，考虑二分答案。

如何判断答案合不合法？

还是避免不了决策。

可以考虑：先凑出尽量多的简单组，然后考虑在保持简单组数量 $\ge mid$ 的同时，分出尽量多的给困难组。

这样就避开了决策，到底要凑出多少简单组，把决策转变为了贪心的追回。

$O(n\log V)$

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

#define x first
#define y second

typedef long long ll;
typedef pair<int,int> PII;

int read() {
	int n=0,f=1;
	char ch=getchar();
	while(ch<'0' || ch>'9') {
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while(ch>='0' && ch<='9') {
		n=(n<<1)+(n<<3)+ch-'0';
		ch=getchar();
	}
	return f==1?n:-n;
}

void write(ll x) {
	if(x<0) {
		putchar('-');
		x=-x;
	}
	if(x>9) write(x/10);
	putchar((x%10)+'0');
}

//========================================================//

const int N=2e5+7;
const ll INF=1e18;

int n;
ll a[N],b[N],c[N];

//========================================================//

ll check(ll x) {
	// the number of competitions >= x 
	ll sum1=0,sum2=0;
	for(int i=1;i<=n;i++) 
		sum1+=min(a[i],b[i]);
	if(sum1<x) return 0;
	for(int i=1;i<=n;i++) 
		sum2+=min(c[i],b[i]-min(a[i],b[i]));
	for(int i=1;i<=n;i++) {
		if(sum2>=x) return 1;
		if(c[i]<=b[i]-min(a[i],b[i])) continue;
		ll d=min({
			c[i]-(b[i]-min(a[i],b[i])),
			min(a[i],b[i]),
			sum1-x
		});
		sum1-=d;
		sum2+=d;
	}
	return sum2>=x;
}

//========================================================//

void input() {
	n=read();
	for(int i=1;i<=n;i++) 
		a[i]=read(),b[i]=read(),c[i]=read();
}

void work() {
	ll l=0,r=INF;
	ll mid,res;
	while(l<=r) {
		mid=(l+r)>>1;
		if(check(mid)) res=mid,l=mid+1;
		else r=mid-1;
	}
	write(res),putchar('\n');
}

int main() {
	int T=read();
	while(T--) {
		input();
		work();
	}
	return 0;
}

```

---

### 题解 9：题解：[ARC201A] CatCoder Double Contest

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-06-25 13:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mv18hbz7

首先令 $b_i\gets \min(a_i+c_i,b_i),a_i\gets \min(a_i,b_i),c_i\gets\min(b_i,c_i)$，因为 $a_i>b_i,c_i>b_i$ 或 $b_i>a_i+c_i$ 的情况多出来的部分是一定用不上的。

不考虑 $b_i$，显然最多举办 $\sum_{i=1}^n a_i$ 场 Div.1，$\sum_{i=1}^n c_i$ 场 Div.2，答案就是这两个较小值。

考虑 $b_i$ 呢？这两个中较小值取不到肯定是因为 $b_i$ 造成的冲突，说明此时 $a_i$ 和 $c_i$ 是过量的，答案即为 $\frac{\sum_{i=1}^n b_i}{2}$ 向下取整。

所以最后答案是上面三个值取最小，容易 $O(n)$ 完成。

[代码和评测记录。](https://atcoder.jp/contests/arc201/submissions/67035780)

---

### 题解 10：题解：AT_arc201_a [ARC201A] CatCoder Double Contest

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-06-24 21:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gbd7e5xe

这里是一个完全不优的解法。

我们要最大化 $\min(d_1,d_2)$。对于一个 $a,b,c$，如果 $a+c\le b$，那么可以 $d_1\gets d_1+a,d_2\gets d_2+a$。否则我们要选择 $a+c-b$ 个删掉。

考虑 $\sum a$ 和 $\sum c$ 大的那一个。尽量要让他“减的更多”。可以算出他减的范围，分类讨论即可。

---

