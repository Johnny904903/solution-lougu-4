# AT_abc416_e [ABC416E] Development

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 最短路, Floyd 算法
- 提供者：洛谷
- 时间限制：3500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc416_e

## 题目描述

AtCoder 国有 $1$ 到 $N$ 编号的 $N$ 个城市，$M$ 条道路，以及 $K$ 个机场。

第 $i$ 条道路连接城市 $A_i$ 和城市 $B_i$，为双向道路，通行时间为 $C_i$。
机场位于城市 $D_1,\ldots,D_K$，有机场的城市之间可以以 $T$ 时间互相到达。

给定 $Q$ 个查询，请依次处理。查询有以下三种类型之一：

- `1 x y t`：在城市 $x$ 和城市 $y$ 之间新建一条双向道路，通行时间为 $t$。
- `2 x`：在城市 $x$ 新建一个机场。
- `3`：设 $f(x,y)$ 为从城市 $x$ 到城市 $y$ 通过道路和机场可达时的最短时间，不可达时为 $0$。请计算 $\sum_{x=1}^{N}\sum_{y=1}^{N}f(x,y)$。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$  
> $A_1$ $B_1$ $C_1$  
> $\vdots$  
> $A_M$ $B_M$ $C_M$  
> $K$ $T$  
> $D_1$ $\dots$ $D_K$  
> $Q$  
> $\mathrm{Query}_1$  
> $\vdots$  
> $\mathrm{Query}_Q$

$\mathrm{Query}_i$ 表示第 $i$ 个查询，其格式和含义如题目描述所述。

## 输出格式

对于每个第 $3$ 种类型的查询，依次输出答案，每行一个。

## 样例

### 样例输入 #1

```text
4 1
1 2 10
2 100
1 3
5
3
1 2 3 60
3
2 4
3
```

### 样例输出 #1

```text
440
280
900
```

## 提示

## 约束条件

- $1\leq N\leq 500$
- $0\leq M\leq 10^5$
- $1\leq A_i < B_i \leq N$
- $1\leq C_i \leq 10^9$
- $0\leq K\leq N$
- $1\leq T\leq 10^9$
- $1\leq D_1 < \dots < D_K \leq N$
- $1\leq Q\leq 1000$
- 对于第 $1$ 种类型的查询，$1\leq x < y \leq N$，$1\leq t\leq 10^9$
- 对于第 $2$ 种类型的查询，$1\leq x\leq N$
- 所有输入均为整数

## 样例解释 1

AtCoder 国有 $4$ 个城市，最初城市 $1$ 和城市 $2$ 之间有一条通行时间为 $10$ 的道路，城市 $1$ 和城市 $3$ 之间有一条通行时间为 $100$ 的道路。  
- 最初，$f(1,2)=f(2,1)=10,\ f(1,3)=f(3,1)=100,\ f(2,3)=f(3,2)=110$，其余均为 $0$，所以 $\sum_{x=1}^{N}\sum_{y=1}^{N}f(x,y)=440$。
- 新增一条城市 $2$ 和城市 $3$ 之间通行时间为 $60$ 的道路。
- $f(1,2)=f(2,1)=10,\ f(1,3)=f(3,1)=70,\ f(2,3)=f(3,2)=60$，其余均为 $0$，所以 $\sum_{x=1}^{N}\sum_{y=1}^{N}f(x,y)=280$。
- 新增一个机场在城市 $4$。
- $f(1,2)=f(2,1)=10,\ f(1,3)=f(3,1)=70,\ f(1,4)=f(4,1)=100,\ f(2,3)=f(3,2)=60,\ f(2,4)=f(4,2)=110,\ f(3,4)=f(4,3)=100$，其余均为 $0$，所以 $\sum_{x=1}^{N}\sum_{y=1}^{N}f(x,y)=900$。

同一对城市之间可以建多条道路，同一城市也可以建多个机场。

由 ChatGPT 4.1 翻译

## 题解（共 36 篇，已抓取 36 篇）

### 题解 1：题解：AT_abc416_e [ABC416E] Development

- 作者：wrz_pussycat296（UID 1918972）
- 发布时间：2026-01-04 22:18
- 点赞：82
- 原文链接：https://www.luogu.com.cn/article/miz6k2ur

## 思路

蒟蒻第一篇绿题题解，求管理一定要给过呀。

相信大家都学过最短路吧。没学过也没关系。

我来讲一讲多源最短路的 Floyd 算法。

其实本质上就是 DP，我们创建一个数组 $a$，设 $a_{i,j}$ 为从城市 $i$ 出发到城市 $j$ 结束的最少时间。

当我们在连完所有的双向道路后，可以进行一下一系列操作。

```cpp
for(int k=1;k<=501;k++)
for(int i=1;i<=501;i++)
for(int j=1;j<=501;j++)
a[i][j]=min(a[i][j],a[i][k]+a[k][j]);
```

我们首先枚举这个点 $k$，点 $k$ 为中转点，然后分别枚举 $i$ 和 $j$，此时如果 $i$ 到 $j$ 的时间比 $i$ 先到 $k$ 再到 $j$ 的时间长，那么我们就把 $i$ 到 $j$ 的最短时间更新为 $i$ 到 $k$ 的最短时间与 $k$ 到 $j$ 的最短时间和。

注意先枚举中转点 $k$ 哈，我就卡在这里卡了很久。

那么，对于从 $x$ 到 $y$ 新加入一条边怎么处理呢？如果全部重新处理一下（即复制一遍上边代码），那复杂度可以达到 $O(Q\times n^3)$ 的，此题的数据无法接受。

我们发现，只有中转点同时带有 $x$，$y$ 的点才有可能发生改变。此时，我们枚举 $i$ 和 $j$，如果 $i$ 先到 $x$ 再到 $y$ 再到 $j$ 的时间比原有时间更少，更新求值。

如果 $i$ 先到 $y$ 再到 $x$ 再到 $j$ 的时间比原有时间更少，也更新求值（特别注意！我在这里也卡了好久）。

然后见代码，至于为什么 $z$ 要 $\times 2$，后文会说的。

```cpp
cin>>x>>y>>z;
jl=z*2;
a[x][y]=min(a[x][y],jl);
a[y][x]=min(a[y][x],jl);
for(int i=1;i<=501;i++)
for(int j=1;j<=501;j++)
a[i][j]=min(a[i][j],a[i][x]+a[x][y]+a[y][j]),a[i][j]=min(a[i][j],a[i][y]+a[y][x]+a[x][j]);
```

下面讲重点了！对于机场怎么处理呢？很难空想想出来，这是基于我大量的刷题才可灵光一现的。

我突然发现我们可以再设立一个点，然后每一个有机场的边都对这一个点连一半的时间，最后所有的机场之间不就是两个一半也就是完整的 $t$ 了吗。

但是，由于浮点数不好处理，所以我们就把所有的边都 $\times 2$ 再连接，最后统计答案时除回来就可以了。

对于统计答案，就好说了。

我们只要枚举一下 $i$，$j$，然后对 $a_{i,j}$ 加和，最后 $\div 2$ 即可。

最后，警告一下不开 long long 见祖宗。

若有哪里没听懂，欢迎私信问。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,q,k,t,x,y,z,a[505][505],jl,o;
signed main(){
    cin>>n>>m;
    for(int i=1;i<=501;i++)
    for(int j=1;j<=501;j++){
        if(i==j)a[i][j]=0;
        else a[i][j]=1e18;
    }
    for(int i=1;i<=m;i++){
        cin>>x>>y>>z;
        jl=z*2;
        a[x][y]=min(a[x][y],jl);
        a[y][x]=min(a[y][x],jl);
    }
    cin>>k>>t;
    while(k--)cin>>x,a[x][501]=t,a[501][x]=t;
    for(int k=1;k<=501;k++)
    for(int i=1;i<=501;i++)
    for(int j=1;j<=501;j++)
    a[i][j]=min(a[i][j],a[i][k]+a[k][j]);
    cin>>q;
    while(q--){
        cin>>o;
        if(o==1){
            cin>>x>>y>>z;
            jl=z*2;
            a[x][y]=min(a[x][y],jl);
            a[y][x]=min(a[y][x],jl);
            for(int i=1;i<=501;i++)
            for(int j=1;j<=501;j++)
            a[i][j]=min(a[i][j],a[i][x]+a[x][y]+a[y][j]),a[i][j]=min(a[i][j],a[i][y]+a[y][x]+a[x][j]);
        }
        else if(o==2){
            cin>>x;
            a[x][501]=t;
            a[501][x]=t;
            for(int i=1;i<=501;i++)
            for(int j=1;j<=501;j++)
            a[i][j]=min(a[i][j],a[i][x]+a[x][501]+a[501][j]),a[i][j]=min(a[i][j],a[i][501]+a[501][x]+a[x][j]);
        }
        else if(o==3){
            jl=0;
            for(int i=1;i<=n;i++)
            for(int j=1;j<=n;j++)
            if(a[i][j]!=1e18)jl+=a[i][j];
            cout<<jl/2<<endl;
        }
    }
}


```

---

### 题解 2：AT_abc416_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-07-27 14:44
- 点赞：55
- 原文链接：https://www.luogu.com.cn/article/l996qeyj

耶耶耶这次 ABC 过了五题噢耶！

兴奋。

好啦来讲讲这个题吧。

给定一个有 $n$ 个节点 $m$ 条边的图，每条边都有一个边权。另外还指定了 $k$ 个特殊点，无论任何时候，任意两个特殊点之前都有一条边权为 $T$ 的边。

现在有 $Q$ 次操作，操作分为三种类型。第一种是在某两个节点之前添加一条指定边权的边。第二种是将某个点新标定为特殊点。第三种是查询节点们两两之间到达所需的边权的总和。

$1 \le n \le 500$，$1 \le m \le 10^5$，$0 \le k \le n$，$1 \le T \le 10^9$，$1 \le Q \le 1000$。

数据范围值得关注，因为 $n$ 只有 $500$，$Q$ 也只有 $1000$。这启发我们一开始跑 Floyd 算出最初的答案，耗费时间 $O(n^3)$，完全可以接受。

但是肯定不能每次操作都重新建图重新跑，因为 $O(Q \times n^3)$ 是完全不支持的。考虑优化。

首先考虑加边操作。只有经过这条边的路径会被更新，那就用双重循环枚举起点 $i$ 和终点 $j$，让它们中途经过当前这条 $x$ 到 $y$ 的边即可。转移方程 $f_{i,j} = \min( f_{i,j} , f_{i,x} + t + f_{y,j} )$，其中 $t$ 为新添边的边权。当然还需要考虑 $y$ 连向 $x$ 的情况，因为是双向边。复制粘贴一下即可。这样就用 $O(n^2)$ 的时间解决了这一次操作。

接下来考虑新增特殊点的操作。这个操作不大好办，因为这等同于新增了 $cnt$ 条边（$cnt$ 代表当前特殊点的数量，最大可取到 $n$），而如果对于每条边执行上面那种 $O(n^2)$ 的操作去更新的话，时间复杂度就又变回了 $O(n^3)$，不可接受。

考虑优化。这里介绍两种方案。

第一种是笔者的赛时做法，算是一种比较猎奇的优化吧。因为我们观察这个转移方程，$f_{i,j} = \min ( f_{i,j} , f_{i,u} + T + f_{x,j} )$，其中 $u$ 是这一轮新增的特殊点。由于 $x$ 不定，但又没有出现在最后更新的 $f$ 表示上（最后更新只需要 $i$ 和 $j$ 的具体值即可），那么 $x$ 究竟是多少，重要性就缩小了。那么考虑第一层循环枚举 $j$，然后用一个变量 $mn$ 统计所有 $x$（当然 $x$ 必须是特殊点）中最小的 $f_{x,j}$。然后枚举 $i$，利用 $mn$ 推出新转移式 $f_{i,j} = \min ( f_{i,j} , f_{i,u} + T + mn)$。当然了也需要考虑反向边。笔者是直接也套在里面了（说白了其实上把 $i$ 和 $j$ 调转一下位置即可，$i$ 表示 $j$，$j$ 表示 $i$），也可以写两个大循环，代码可能会更清晰一些吧。那么时间复杂度就成功降为 $O(n^2)$ 了。

还有一种是笔者赛后听机房同学说的做法。由于要求特殊点全部联通，不妨建一个虚点 $0$ 并连向所有特殊点，这样子特殊点就全部联通了。边权是多少？$\frac{T}{2}$？但是这样有点麻烦，需要上浮点数，所以不妨让特殊点到虚点为 $t$，而虚点到特殊点为 $0$，这样就方便多啦。

最后一种统计操作直接枚举累加就行，这个毫无难度吧。

所以最终的时间复杂度为 $O(Q \times n^2)$。

好啦，最后给大家贴一下赛时代码吧，用的是第一种优化方法。由于笔者太懒不想再重写一遍建虚点的做法了，但是这里给各位一个[其他人的虚点做法代码](https://atcoder.jp/contests/abc416/submissions/67950445)吧（注意这份代码的虚点为 $n+1$ 而并非上面提到的 $0$）！

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const LL Inf = 0x3f3f3f3f3f3f3f3f;
LL n,m,f[505][505],c[505],cnt,tim,Q;bool v[505];
int main(){
    cin>>n>>m;
    memset(f,0x3f,sizeof(f));
    for(int i=1;i<=n;i++)f[i][i]=0;
    for(int i=1;i<=m;i++){
        LL x,y,z;cin>>x>>y>>z;
        f[x][y]=min(f[x][y],z),f[y][x]=min(f[y][x],z);
    }
    cin>>cnt>>tim;for(int i=1;i<=cnt;i++){cin>>c[i];v[c[i]]=1;}
    for(int i=1;i<=cnt;i++)for(int j=1;j<=cnt;j++)
        f[c[i]][c[j]]=min(f[c[i]][c[j]],tim);
    for(int k=1;k<=n;k++)for(int i=1;i<=n;i++)
        for(int j=1;j<=n;j++)f[i][j]=min(f[i][j],f[i][k]+f[k][j]);
    cin>>Q;
    while(Q--){
        int opt;cin>>opt;
        if(opt==1){
            LL x,y,z;cin>>x>>y>>z;
            for(int i=1;i<=n;i++)for(int j=1;j<=n;j++){
                f[i][j]=min(f[i][j],f[i][x]+z+f[y][j]);
                f[i][j]=min(f[i][j],f[i][y]+z+f[x][j]);
            }
        }
        else if(opt==2){
            int u;cin>>u;
            if(v[u])continue;v[u]=1,c[++cnt]=u;
            for(int i=1;i<=cnt;i++)
                f[u][c[i]]=min(f[u][c[i]],tim),f[c[i]][u]=min(f[c[i]][u],tim);
            for(int j=1;j<=n;j++){
                LL mn=Inf;for(int y=1;y<cnt;y++)mn=min(mn,f[c[y]][j]);
                for(int i=1;i<=n;i++)f[i][j]=min(f[i][j],f[i][u]+tim+mn);
                mn=Inf;for(int y=1;y<cnt;y++)mn=min(mn,f[j][c[y]]);
                for(int i=1;i<=n;i++)f[j][i]=min(f[j][i],mn+tim+f[u][i]);
            }
        }
        else{
            LL ans=0;
            for(int i=1;i<=n;i++)
                for(int j=1;j<=n;j++)ans+=(f[i][j]>=Inf?0:f[i][j]);
            cout<<ans<<"\n";
        }
    }
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦点一个小小的赞，真是太感谢啦！

---

### 题解 3：[ABC416E] Development 題解

- 作者：DengDuck（UID 501947）
- 发布时间：2025-07-27 19:55
- 点赞：44
- 原文链接：https://www.luogu.com.cn/article/mvkm8arh

笨蛋，這個數據範圍一看就是讓 $\mathcal O(n^3+n^2q)$ 通過的啦，一看就是 Floyd 啦！

真是雜魚，這個機場本質上不就是建一個虛點 $0$，然後讓 $0$ 和所有機場之間建立一個 $\dfrac T 2$ 的雙向邊就可以了嗎！小數怎麼做？笨蛋！直接邊權都乘上 $2$ 最後再除掉就可以了啊（臉紅，氣鼓鼓）！這樣，不就只有加邊操作了嗎！

嗚嗚嗚，可是我完全不知道應該怎麼支持修改操作啊！

什麼？按照邊考慮？可是 Floyd 難道不是這樣的......嗚嗚？什麼？居然是對的？騙人的吧！注意到加邊 $u\to v$ 能給 $F_{i,j}$ 帶來變化的要求是新的最短路進過了 $u\to v$，所以要麼是 $i\to \cdots \to u\to v\to \cdots \to j$ 要麼是 $i\to \cdots \to v\to u\to \cdots \to j$，這個直接枚舉 $i,j$ 就可以更新 $F_{i,j}$ 了！

嗚嗚，已經完全要忘記 Floyd 的形狀了......

想看代碼嗎？好吧，就給你一個人看哦......

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const int N=505;
const LL Inf=1e18;
int n,m,k;
LL F[N][N],T;
inline void Upd(int x,int y,LL w)
{
	for(int i=0;i<=n;i++)
	for(int j=0;j<=n;j++)F[i][j]=F[j][i]=min({F[i][j],F[i][x]+w+F[y][j],F[i][y]+w+F[x][j]});
}
inline void Work()
{
	cin>>n>>m;
	for(int i=0;i<=n;i++)
	for(int j=0;j<=n;j++)if(i!=j)F[i][j]=Inf;
	for(int i=1,u,v,w;i<=m;i++)
	{
		cin>>u>>v>>w;
		F[u][v]=F[v][u]=min(F[u][v],w*2ll);
	}
	cin>>k>>T;
	for(int i=1,x;i<=k;i++)
	{
		cin>>x;
		F[x][0]=F[0][x]=T;
	}
	for(int k=0;k<=n;k++)
	for(int i=0;i<=n;i++)
	for(int j=0;j<=n;j++)F[i][j]=min(F[i][j],F[i][k]+F[k][j]);
	int Q;cin>>Q;
	for(int i=1,o,x,y,w;i<=Q;i++)
	{
		cin>>o;
		if(o==1)
		{
			cin>>x>>y>>w;
			F[x][y]=F[y][x]=min(F[x][y],w*2ll);
			Upd(x,y,w*2);
		}
		if(o==2)
		{
			cin>>x;
			F[x][0]=F[0][x]=T;
			y=0;
			Upd(x,y,T);
		}
		if(o==3)
		{
			LL Ans=0;
			for(int i=1;i<=n;i++)
			for(int j=1;j<=n;j++)if(F[i][j]!=Inf)Ans+=F[i][j];
			cout<<Ans/2<<endl;
		}
	}
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;T=1;
	while(T--)Work();
}
```

---

### 题解 4：题解：AT_abc416_e [ABC416E] Development

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-07-27 19:13
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/mkdyqkbv

值域不大，而且是全源最短路，考虑 Floyd。

最原始的图直接 $O(n^3)$ 跑一遍就行。

接下来想想怎么维护飞机场的操作。

考虑建一个虚点把所有的飞机场与其相连，这样每新建一个飞机场都相当于在图中增加一条边。

每次操作需要做的事就变成在原图中增加一条边。

枚举点对 $(u,v)$，如果它们的最短路径经过新增的边 $(x,y)$，那么 $dis_{u,v}\gets dis_{u,x}+dis_{y,v}+w$，其中 $w$ 是边权。

当然无向边反过来同理。

于是每次询问都容易做到 $O(n^2)$。

总复杂度 $O(qn^2)$，能过。

实现可以参考灾后重建那题。

代码写的很蠢。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int floyd[505][505];
int read(){
    int sum=0,fish=1;
    char c=getchar_unlocked();
    while((c<'0'||c>'9')&&c!='-')c=getchar_unlocked();
    if(c=='-')fish=-1,c=getchar_unlocked();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=getchar_unlocked();
    return sum*fish;
}
void print(int x){
    if(x<0)putchar_unlocked('-'),x=-x;
    if(x<10)putchar_unlocked(x+'0');
    else print(x/10),putchar_unlocked(x%10+'0');
}
signed main(){
    int n=read(),m=read(),Q,T;
    for(int i=1;i<=n+1;i++)
    for(int j=1;j<=n+1;j++)
    if(i!=j)floyd[i][j]=1e18;
    while(m--){
        int u=read(),v=read(),w=read()*2;
        floyd[u][v]=min(floyd[u][v],w);
        floyd[v][u]=min(floyd[v][u],w);
    }
    m=read(),T=read();
    while(m--){
        int u=n+1,v=read(),w=T;
        floyd[u][v]=min(floyd[u][v],w);
        floyd[v][u]=min(floyd[v][u],w);
    }
    for(int k=1;k<=n+1;k++)
    for(int i=1;i<=n+1;i++)
    for(int j=1;j<=n+1;j++)
    floyd[i][j]=min({floyd[i][j],floyd[i][k]+floyd[k][j]});
    // cout<<floyd[1][2];
    Q=read();
    while(Q--){
        int op=read();
        if(op==1){
            int u=read(),v=read(),w=read()*2;
            for(int j=1;j<=n+1;j++)
            for(int k=j+1;k<=n+1;k++)
            floyd[k][j]=floyd[j][k]=min({floyd[j][k],
            floyd[j][u]+floyd[v][k]+w,floyd[j][v]+floyd[u][k]+w});
        }else if(op==2){
            int u=n+1,v=read(),w=T;
            for(int j=1;j<=n+1;j++)
            for(int k=j+1;k<=n+1;k++)
            floyd[k][j]=floyd[j][k]=min({floyd[j][k],
            floyd[j][u]+floyd[v][k]+w,floyd[j][v]+floyd[u][k]+w});
        }else{
            int ans=0;
            for(int i=1;i<=n;i++)
            for(int j=1;j<=n;j++)
            if(floyd[i][j]!=1e18)
            ans+=floyd[i][j];
            print(ans/2),putchar('\n');
        }
    }
    return 0;
}
```

---

### 题解 5：题解：AT_abc416_e [ABC416E] Development

- 作者：wusixuan（UID 1038826）
- 发布时间：2025-07-27 08:09
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/syx38pou

多谢 @luqyou 大佬指点。

注意到 $n \le 500$ 而且 $q \le 1000$，所以预测一下复杂度，应该是 $O(qn^2)$ 的。

发现操作三需要我们维护全源最短路，所以考虑 Floyd 实时维护最短路。然后考虑这三个操作分别怎么维护。

对于操作三，显然就直接暴力枚举 $i,j$，然后查 Floyd 的表即可。

对于操作一，显然加边之后的图和加边之前的图只是相差了一条边，所以只有经过这条边的路径的起点和终点之间的最短路可能会变化。枚举起点和终点，然后用经过这条边的路径更新即可。

但是，考虑操作二。我们会发现这次是不止加了一条边，所以普通的加边无法维护。于是考虑对原图做一些修改。

考虑建虚点，将所有的有机场城市都连接到这个虚点上，边权是 $\frac{t}{2}$，这样就可以自然的维护机场之间的完全图了。回看操作二，发现将这个点变成机场，等价于在这个点和虚点之间连一条 $\frac{t}{2}$ 边权的边。

因为 $\frac{t}{2}$ 可能会是一个浮点数，所以可以把原图中所有边权翻倍，在操作三要输出答案的时候再除以 $2$ 即可。

最后，注意开 `long long`。复杂度 $O(qn^2)$.

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int n, m;
const int N = 510;
int a[N][N];
bool f[N];
int k, t;
int sum[N];

signed main() {
	cin >> n >> m;
	for (int i = 1; i <= n + 1; i++)
		for (int j = 1; j <= n + 1; j++)
			a[i][j] = 2e18;
	for (int i = 1; i <= n + 1; i++)
		a[i][i] = 0;
	for (int i = 1; i <= m; i++) {
		int x, y, z;
		cin >> x >> y >> z;
		z *= 2;
		a[x][y] = a[y][x] = min(a[x][y], z);
	}
	cin >> k >> t;
	for (int i = 1; i <= k; i++) {
		int x;
		cin >> x;
		f[x] = 1, a[x][n + 1] = a[n + 1][x] = t;
	}
	for (int k = 1; k <= n + 1; k++)
		for (int i = 1; i <= n + 1; i++)
			for (int j = 1; j <= n + 1; j++)
				a[i][j] = min(a[i][j], a[i][k] + a[k][j]);
	int q;
	cin >> q;
	while (q--) {
		int op;
		cin >> op;
		if (op == 1) {
			int x, y, z;
			cin >> x >> y >> z;
			z *= 2;
			a[x][y] = a[y][x] = min(a[x][y], z);
			for (int i = 1; i <= n + 1; i++)
				for (int j = 1; j <= n + 1; j++)
					a[i][j] = min(a[i][j], min(a[i][x] + a[y][j], a[i][y] + a[x][j]) + z);
		} else if (op == 2) {
			int x;
			cin >> x;
			if (f[x])
				continue;
			int y = n + 1, z = t;
			a[x][y] = a[y][x] = min(a[x][y], z);
			for (int i = 1; i <= n + 1; i++)
				for (int j = 1; j <= n + 1; j++)
					a[i][j] = min(a[i][j], min(a[i][x] + a[y][j], a[i][y] + a[x][j]) + z);
		} else {
			int ans = 0;
			for (int i = 1; i <= n; i++)
				for (int j = 1; j <= n; j++)
					if (a[i][j] <= 2e15)
						ans += a[i][j];
			cout << ans / 2 << endl;
		}
	}
	return 0;
}

```

---

### 题解 6：题解：AT_abc416_e [ABC416E] Development

- 作者：正负君（UID 389884）
- 发布时间：2026-03-26 11:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/15mm0yck

## 思路

对于操作 1，直接加边即可。

对于操作 2，若 $K$ 个机场互相连边非常麻烦，可以建一个“天空”点，将所有机场统一连向天空，由机场指向天空的边权为 $T$，由天空指向机场的边权为 $0$，免于处理浮点数。

对于操作三，需要统计所有城市的最短时间之和。容易发现，连边之后，并不需要再跑一遍 Floyd，枚举城市 $i$ 与 $j$，只需要看一眼走 $(x,y)$ 这条新边会不会迭代掉原来的。

$$f_{i,j}=\min\{f_{i,j},f_{i,x}+f_{x,y}+f_{y,j},f_{i,y}+f_{y,x}+f_{x,j}\}$$

时间复杂度 $O(QN^2)$。

---

### 题解 7：题解：AT_abc416_e [ABC416E] Development

- 作者：Chen78999（UID 819328）
- 发布时间：2025-07-27 14:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9ibc0chn

## 题意简述

给定一张无向图，有 $N$ 个点和 $M$ 条边，每条边都有一个正的代价。此外，还有 $K$ 个点有机场，可以用 $T$ 的代价从任何一个有机场的点到另一个有机场的点。现在有三种操作：

1. 加边。
2. 在指定点上建设机场。
3. 求所有可达点对的最少代价之和。

我们需要处理所有 $Q$ 个操作，并输出所有第三种操作的结果。

## 朴素做法

如果我们每遇到一次 3 操作就用 Floyd 求一次全源最短路，那么最坏复杂度为 ${\color{red}O(N^3Q)}$，代入题目中变量 $N \le 500$，$Q \le 1000$ 后，计算得 $N^3Q = 1.25 \times {10}^{11}$，显然无法通过。

所以我们必须考虑优化。

## 优化

我们可以先考虑操作较少的情况。

### 没有加边操作和机场的情况

这时，我们可以预先用 Floyd 求一遍最短路并求和，然后可以 $O(1)$ 回答每个询问，时间复杂度为 $O(N^3+Q)$。

### 有加边操作的情况

同样地，我们可以预先用 Floyd 求一遍所有点对间的最短路。

当 $x$ 和 $y$ 之间添加了一条代价为 $t$ 的边时，$i$ 和 $j$ 之间的最少代价就会变成以下其中之一：
- 从 $i$ 出发到达 $x$，然后通过新边到达 $y$，最后到达 $j$ 的代价；
- 从 $i$ 出发到达 $y$，再经过新边到达 $x$，然后到达 $j$ 的代价；
- 保持不变。

所以此时我们可以先用 $O(N^3)$ 预处理，然后 $O(N^2)$ 处理每个询问，时间复杂度为 $O(N^3+N^2Q)$。

### 有加边操作和机场的情况

如果每个城市都有机场，那么最多可以得到 $N^2$ 条边。如果每建一个机场，就在所有有机场的城镇之间添加边，并重新计算最少代价，总共需要 $O(N^2)$ 时间，总时间复杂度将达到 $O({\color{red}N^4}+N^2Q)$，无法通过。即使等到操作 3 再执行 Floyd 算法，情况也是一样。

#### 正解

我们注意到，可以维护每个节点到最近机场的最少代价，第 $i$ 号节点到最近机场的最少代价记作 $A_i$。如果从第 $i$ 号节点无法到达任何一个机场，则 $A_i = +\infty$。

这样对每个加机场的操作，我们只需要 $O(N)$ 更新每个点到最近有机场城市的最少代价即可。

:::::warning[注意]{open}
对于每个加边操作，**加边完成后也要更新每个点到最近有机场城市的最少代价**。对应代码95-102行。

::::info[例子]
考虑以下情况：

一共有 $4$ 个顶点，从第一个点到第二个点代价为 $1$，从第二个顶点到第三个顶点代价为 $100$。

$T = 10$，节点 $3,4$ 有机场。

有以下两个操作：

1. 添加一条连接点 $1$ 和 $3$ 的边，代价为 $2$。
2. 求所有可达点对的最少代价之和。

如果在加边完成后不更新每个点到最近有机场城市的最少代价，则 $A_1$ 仍为 $101$ （应该为 $2$），**在计算节点 $1$ 到节点 $4$ 的代价时会发生错误**。
::::

:::::

这时，从第 $x$ 个节点到第 $y$ 个节点的代价可表示为以下两者的最小值：

- 只经过公路的代价。
- 先到最近的机场，坐飞机到另一个机场后再到第 $y$ 个节点的总代价，即 $A_x + T + A_y$。

这样，我们可以先 $O(N^3)$ 预处理所有点对间最短路径，$O(N^2)$ 处理第一种和第三种操作，$O(N)$ 处理第二种操作，总时间复杂度为 $O(N^3+N^2Q)$。

## Code

```c++ line-numbers lines=95-102
#include <bits/stdc++.h>
using namespace std;
using uint = unsigned int;
using ll = long long;
using ull = unsigned long long;
using vi = vector<int>;
using pii = pair<int, int>;

template<typename I>
inline bool in_range(I num, I minv, I maxv) {
	return num >= minv && num <= maxv;
}

template<typename I>
inline bool out_of_range(I num, I minv, I maxv) {
	return !in_range(num, minv, maxv);
}
#define rep(index,start,end) for(decltype((start)+0) index=(start),__=(end);(index)<=__;++index)
#define all(x) x.begin(),x.end()

template<typename T>
T & chmax(T & a, const T & b) {
	if (b > a) a = b;
	return a;
}
template<typename T>
T & chmin(T & a, const T & b) {
	if (b < a) a = b;
	return a;
}


int n,m,k,T;
vector<pii> edges[510];
ll d[510][510], e[510][510], a[510];
bool airport[510], exists[510][510];
ll dist[510][510];
set<int> hasairport;

void setup() {
	
}

void Floyd() { // Floyd 算法
	rep(k,1,n) rep(i,1,n) rep(j,1,n) {
		chmin(d[i][j], d[i][k] + d[k][j]);
	}
}

void solve(int testcase = 0) {
	cin>>n>>m;
	rep(i,1,n) rep(j,1,n) d[i][j] = 0x3f3f3f3f3f3f3f3fll;
	rep(i,1,n) d[i][i] = 0;
	rep(i,1,m) {
		int u,v;
		ll w;
		cin>>u>>v>>w;
		chmin(d[u][v],w);
		chmin(d[v][u],w);
	}
	Floyd();
	cin>>k>>T;
	int airver = 1;

	memset(a, 0x3f, sizeof(a));
	rep(j,1,k) {
		int x;
		cin>>x;
		airport[x] = true;
		hasairport.insert(x);
		rep(i,1,n) chmin(a[i], d[i][x]);
	}
	int q,ver = 1, nowver = 0, nowairver = 0;
	ll ans = 0;
	cin>>q;
	while (q--) {
		int mode;
		cin>>mode;
		if (mode == 1) {
			int u,v;
			ll w;
			cin>>u>>v>>w;
			chmin(d[u][v],w);
			chmin(d[v][u],w);
			ver++;
			rep(i,1,n) rep(j,1,n) {
				if (d[i][u] < 0x3f3f3f3f3f3f3f3fll){
					chmin(d[i][j], d[i][u] + w + d[v][j]);
					chmin(d[i][j], d[i][v] + w + d[u][j]);
				}

			}

			
			rep(i,1,n) { // 这是一个坑！
				a[i] = 0x3f3f3f3f3f3f3f3fll;
				if (airport[i]) a[i] = 0;
				for (auto j: hasairport) {
					if (i == j) continue;
					chmin(a[i], d[i][j]);
				}
			}

		} else if (mode == 2) {
			int x; cin >> x;
			airport[x] = true;
			hasairport.insert(x);
			ver++;
			airver ++;
			a[x] = 0;
			rep(i,1,n) {
				chmin(a[i], d[i][x]);
			}
		} else {
			// mode = 3
			ll ans = 0;
			rep(i,1,n) rep(j,1,n) {
				ll tmp = min(d[i][j], a[i]+T+a[j]);
				if (tmp < 0x3f3f3f3f3f3f3f3fll) {
					ans += tmp;
				}
				// cout<<tmp<<" \n"[j==n];
			}
			

			cout<<ans<<endl;
			
		}
	}
}


int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	setup();
	int T = 1;
	// cin >> T;
	rep(testcase, 1, T) {
		solve(testcase);
	}
	return 0;
}

```

---

### 题解 8：题解：AT_abc416_e [ABC416E] Development

- 作者：Star_F（UID 1014580）
- 发布时间：2025-07-27 16:28
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wn96h1yn

## 简易题目：
初始给你一个 $n$ 个结点，$m$ 条边的无向图。有 $k$ 个点有机场，可以在 $T$ 小时内可以任意往返。

有 $Q$ 个询问，三个操作：

1. 新建一条连接 $x$，$y$，边权为 $t$ 的边。
2. 在 $x$ 建机场。
3. 定义 $f(x,y)$ 为从 $x$ 到 $y$ 所需的最小小时数，不可到达为 $0$，求$\sum_{x=1}^{N}\sum_{y=1}^{N}f(x,y)$。

$1 \leq n \leq 500, \leq Q \leq 1000$。

## 题目思路：
首先看到要求 $f(x,y)$，肯定要求最短路。由于 $n\le 500$，且要计算任意两点的最短距离，可以考虑 Floyd。

先预处理出任意两点的最短距离，再维护一个数组 $d$，$d_i$ 表示离点 $i$ 最近机场的距离。这样我们在回答操作三中使用机场走的最短总小时数为 $d_x+T+d_y$。可以理解为先从 $x$ 走到机场，然后用 $T$ 小时飞到离 $y$ 最近的机场，然后再走到 $y$。

然后操作一和操作二暴力更新即可。具体可以结合代码深度理解一下。

最后：插入一条边更新任意两点的距离的时间复杂度是 $\mathcal O(n^2)$，总时间复杂度为 $\mathcal O(Qn^2)$。

## 代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define FOR(i, a, b) for (int i = (a); i <= (b); ++i)
#define ROF(i, a, b) for (int i = (a); i >= (b); --i)
#define DEBUG(x) cerr << #x << " = " << x << endl
#define ll long long
typedef pair <int, int> PII;
typedef unsigned int uint;
typedef unsigned long long ull;
#define i128 __int128
#define fi first
#define se second
mt19937 rnd(chrono::system_clock::now().time_since_epoch().count());
#define ClockA clock_t start, end; start = clock()
#define ClockB end = clock(); cerr << "time = " << double(end - start) / CLOCKS_PER_SEC << "s" << endl;
#define int long long
inline int rd(){
    int x = 0, f = 1;
    char ch = getchar();
    while (ch < '0' || ch > '9'){
        if (ch == '-')
            f = -1;
        ch = getchar();
    }
    while (ch >= '0' && ch <= '9')
        x = (x << 3) + (x << 1) + ch - '0', ch = getchar();
    return x * f;
}
#define rd rd()

void wt(int x){
    if (x < 0)
        putchar('-'), x = -x;
    if (x > 9)
        wt(x / 10);
    putchar(x % 10 + '0');
    return;
}
void wt(char x){
    putchar(x);
}
void wt(int x, char k){
    wt(x),putchar(k);
}

namespace Star_F{
    const int INF = 1e18, N = 505;
    int n, m, K, T, q, dis[N][N], d[N], D[N];
    bool f[N];
    void Main(){
        //初始化任意两点的最短距离 dis 数组。
        n = rd, m = rd;
        for (int i = 1; i <= n; i++)
            for (int j = 1; j <= n; j++)
                dis[i][j] = (i == j) ? 0 : INF;
        for (int i = 0; i < m; ++i) {
            int a = rd, b = rd, c = rd;
            dis[a][b] = dis[b][a] = min(dis[a][b], c);
        }
        for (int k = 1; k <= n; k++)
            for (int i = 1; i <= n; i++)
                for (int j = 1; j <= n; j++)
                    if (dis[i][k] != INF && dis[k][j] != INF)
                        dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j]);
        K = rd, T = rd;
        memset(f, 0, sizeof(f));
        for (int i = 1; i <= K; i++) {
            D[i] = rd;
            f[D[i]] = 1;
        }

        //初始化数组 d。
        for (int i = 1; i <= n; i++) {
            d[i] = INF;
            for (int j = 1; j <= n;j++)
                if(f[j])
                    d[i] = min(d[i], dis[i][j]);
        }
        q = rd;
        while (q--) {
            int opt = rd;
            if (opt == 1) {
                int x = rd, y = rd, t = rd;
                //暴力插入一条边 (x,y)，更新 dis 数组。
                if(t<dis[x][y]){
                    for (int i = 1; i <= n; i++) {
                        for (int j = 1; j <= n; j++) {
                            if (dis[i][x] != INF && dis[y][j] != INF)
                                dis[i][j] = dis[j][i] = min(dis[i][j], dis[i][x] + t + dis[y][j]);
                            if (dis[i][y] != INF && dis[x][j] != INF)
                                dis[i][j] = dis[j][i] = min(dis[i][j], dis[i][y] + t + dis[x][j]);
                        }
                    }
                }
                // 因为 dis 有的值改动，所以再更新一下 d 数组。
                for (int i = 1; i <= n; i++) {
                    d[i] = INF;
                    for (int j = 1; j <= n; j++)
                        if(f[j])
                            d[i] = min(d[i], dis[i][j]);
                }
            } 
            //暴力更新 d 数组。
            else if (opt == 2) {
                int x = rd;
                if (f[x]) continue;
                f[x] = 1;
                for (int i = 1; i <= n; i++)
                    d[i] = min(d[i], dis[i][x]);
            } 
            else if (opt == 3) {
                int ans = 0;
                for (int i = 1; i <= n; i++) {
                    for (int j = 1; j <= n; j++) {
                        if (i == j) continue;
                        int t1 = dis[i][j];  //直接走
                        int t2 = (d[i] != INF && d[j] != INF) ? (d[i] + T + d[j]) : INF;  //使用机场
                        if (min(t1, t2) < INF)
                            ans += min(t1, t2);
                    }
                }
                cout << ans << endl;
            }
        }
    }
}

signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ClockA;
    int T=1;
    // T=rd;
    while(T--) Star_F::Main();
    // ClockB;
    return 0;
}
```

---

### 题解 9：题解：AT_abc416_e [ABC416E] Development

- 作者：koukilee（UID 907119）
- 发布时间：2025-07-30 20:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z21uanal

发现 $n$ 相对较小，又要求全源最短路，所以使用 Floyd。

先考虑没有飞机场的情况，那么 $Q$ 次询问就是动态加边和查询。

Floyd 动态加边可以 $O(n^2)$ 实现，只需要枚举 $i, j$，并将添加的边的端点 $x, y$ 作为中转点，便可转移：$dis_{i, j} \leftarrow \min(dis_{i,j}, dis_{i, x} + v + dis_{y, j})$。

发现 $k$ 个飞机场之间的点两两可达，相当于是完全图，如果直接建边复杂度一定是错误的。

于是想到建立一个虚点 $S$，作为飞机场之间的的枢纽。

每个有飞机场的城市 $D_k$ 到达这个虚点，连一条 $D_k\rightarrow S$ 的边权为 $T$ 的边。

通过这个点到达其它城市，连一条 $S\rightarrow D_k$ 边权为 $0$ 的边。

这样下来对于添加飞机场的操作，每次只需要多添加两条边。

总时间复杂度：$O(n^3 + Qn^2)$。

发现 Atcoder 真的很喜欢出 Floyd 动态加边的题目...

[code](https://atcoder.jp/contests/abc416/submissions/68052117)

---

### 题解 10：题解：AT_abc416_e [ABC416E] Development

- 作者：Emptyhanded（UID 358999）
- 发布时间：2025-07-27 08:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/iod2mguw

upd on 2025.7.30：修改了latex格式相关

### 题目大意
图上分为关键点（即原题中的机场）和非关键点，边有权值（不一定联通），关键点之间可以花费 $K$ 的时间相互到达。进行如下操作：
- 建边
- 将某节点设为关键点
- 询问图上任意联通的两点的最短路之和
### 题解
观察到数据范围较小，发现可以用类似于 Floyd 算法动态维护。

Floyd 算法的本质是枚举中间节点，通过中间结点更新任意两点之间的最短路。观察到本题所有修改操作只和一个点有关。即删去更新的点对其他节点之间有影响，当且仅当最短路经过该点。所以每次操作以修改的点为中间结点，枚举图上两点，再次更新最短路，并同时维护答案（也可以到最后一起计算）。
### 时间复杂度
Floyd 算法预处理全局最短路复杂度为 $O(n^3)$。

单词询问，枚举图上两点并更新最短路，为 $O(n^2)$。

总时间复杂度为 $O(n^3+Qn^2)$，在3.5s的时限下足以通过。

### Talk is cheap, show me the code

赛时代码，码风不好见谅：
```cpp
#include <bits/stdc++.h>

using ll=long long;

#define mems(x,y) memset(x,y,sizeof(x))
#define pii std::pair<int,int>
#define int long long
#define debug if(online_judge)
bool online_judge=true;

// #define MultisetInput true;
const int N = 505;
namespace INPUT_SPACE {
    const int S=(1<<20)+5;
    char B[S],*H,*T;inline int gc(){if(H==T) T=(H=B)+fread(B,1,S,stdin);return (H==T)?EOF:*H++;}
    inline unsigned int read(){unsigned int x,ch;while((ch=gc())<'0'||ch>'9');x=ch^'0';while((ch=gc())>='0'&&ch<='9') x=x*10+(ch^'0');return x;}
}using INPUT_SPACE::read;
int n,m,value,Q,D,sum;
int w[N][N],dis[N][N];
bool vis[N];
void solve(void) {
    n=read(),m=read();
    for(int i=1;i<=n;i++) //初始化dis数组
        for(int j=1;j<=n;j++) 
            if(i==j) dis[i][i]=0;
            else dis[i][j]=1e18;
    for(int i=1;i<=m;i++) {
        int u=read(),v=read(),tmp=read();
        w[u][v]=std::min(w[u][v],tmp);
        w[v][u]=std::min(w[v][u],tmp);
        dis[u][v]=std::min(dis[u][v],tmp);
        dis[v][u]=std::min(dis[v][u],tmp);
    }

    D=read();value=read();
    for(int i=1;i<=D;i++) { //对关键节点打标记
        int u=read();
        vis[u]=true;
    }
    for(int i=1;i<=n;i++) { //更新关键节点之间的距离
        for(int j=1;j<=n;j++) {
            if(vis[i]&&vis[j]) {
                w[i][j]=std::min(w[i][j],value);
                w[j][i]=std::min(w[j][i],value);
                dis[i][j]=std::min(dis[i][j],value);
                dis[j][i]=std::min(dis[j][i],value);
            }
        }
    }
    for(int k=1;k<=n;k++) //Floyd 算法
        for(int i=1;i<=n;i++)
            for(int j=1;j<=n;j++)
                dis[i][j]=std::min(dis[i][j],dis[i][k]+dis[k][j]);
    for(int i=1;i<=n;i++)
        for(int j=1;j<=n;j++) 
            if(dis[i][j]!=1e18) sum+=dis[i][j];
    Q=read();
    while(Q--) {
        int opt=read();
        if(opt==1) {
            int u=read(),v=read(),tmp=read();
            for(int i=1;i<=n;i++) { //枚举两点，通过新建边更新最短路
                for(int j=1;j<=n;j++) {
                    if(dis[i][j]!=1e18) sum-=dis[i][j];
                    dis[i][j]=std::min({dis[i][j],dis[i][u]+dis[v][j]+tmp,dis[i][v]+dis[u][j]+tmp});
                    if(dis[i][j]!=1e18) sum+=dis[i][j];
                    //这是我更新答案的方式，先用sum减掉原来的答案，再加上更新后的答案，操作2同理
                }
            }
        }
        if(opt==2) {
            int u=read();
            for(int i=1;i<=n;i++) //枚举两点，通过新建关键点更新最短路
                for(int j=1;j<=n;j++)
                    if(vis[j]) {//双向边，答案要乘2
                        if(dis[i][u]!=1e18) sum-=2*dis[i][u];
                        dis[i][u]=std::min(dis[i][u],dis[i][j]+value);
                        dis[u][i]=dis[i][u];
                        if(dis[i][u]!=1e18) sum+=2*dis[i][u];
                    }
            vis[u]=true;
            for(int i=1;i<=n;i++) //更新答案
                for(int j=1;j<=n;j++) {
                    if(dis[i][j]!=1e18) sum-=dis[i][j];
                    dis[i][j]=std::min(dis[i][j],dis[i][u]+dis[u][j]);
                    if(dis[i][j]!=1e18) sum+=dis[i][j];
                }
        }
        if(opt==3) {
            printf("%lld\n",sum);
        }
    }
}

signed main() {
#ifdef ONLINE_JUDGE
    online_judge=false;
#endif
    int T=1;
#ifdef MultisetInput
    scanf("%lld\n",&T);
#endif
    while(T--) solve();
    return 0;
}
```

### 闲话
![](https://cdn.luogu.com.cn/upload/image_hosting/u6lvlcip.png)
赛后三分钟过掉本题，绝望.jpg。

---

### 题解 11：题解：AT_abc416_e [ABC416E] Development

- 作者：son_son（UID 1254703）
- 发布时间：2025-07-27 00:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e8wf369w

# 思路

~~真服了又是赛后一分钟才过，老是这么演我。~~

很迅速地就能考虑到，这个点很少边很多的的全员最短路应该用 floyd 来做。

其次可以注意到，这些建了机场的城市就相当于两两之间连了一条边。

接下来考虑每次询问。

对于操作 1 其实非常好搞，也很经典。联想到 floyd 的原理：每次在图中释放一个新点，再两两枚举边，用经过新点的路径更新最短路。这时，我们可以把这个点换成新加的边，再两两枚举边刷新一下经过这条新加边的最短路。

时间复杂度 $O(QN^{2})$。能搞。

对于操作 2 就有些麻烦了。每次建一个机场都相当于和之前的每个机场连一条边，要对这么多边做操作 1 绝对超时了。这怎么办呢？

我们可以把这群飞机场看做一个团，不管从这个团的那进哪出都是时间 $T$ 的。

可以发现，我们其实不用管两个点从哪上机从哪下机，因为不管在哪上下所耗的时间都是一样的！所以只需要找到距离每个城市最近的机场就可以了。

这件事需要在初始化，操作 1 和操作 2 的时候做。

之后每两点间的最短路就可以由他们到最近飞机场的距离和再加上 $T$。

时间复杂度 $O(QN^{2})$。能搞。

操作 3 直接暴力。

时间复杂度 $O(QN^{2})$。搞完！！（致敬zj老师）

AC Code:

```cpp
#include<bits/stdc++.h>
using namespace std;
long long _,n,m,k,t,d[505],mp[505][505],ap[505],ans;
int main(){
    scanf("%lld%lld",&n,&m);
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(i!=j)mp[i][j]=mp[j][i]=0x3f3f3f3f3f3f;
        }
    }
    for(int i=1;i<=m;i++){
        long long x,y,z;
        scanf("%lld%lld%lld",&x,&y,&z);
        mp[x][y]=mp[y][x]=min(z,mp[x][y]);
    }
    scanf("%lld%lld",&k,&t);
    for(int i=1;i<=k;i++){
        scanf("%lld",&d[i]);
    }
    scanf("%lld",&_);
    for(int i=1;i<=k;i++){
        for(int j=1;j<i;j++){
            mp[d[i]][d[j]]=mp[d[j]][d[i]]=min(mp[d[i]][d[j]],t);
        }
    }
    for(int i=1;i<=n;i++){
        long long nmin=0x3f3f3f3f3f3f3f3f;
        for(int j=1;j<=k;j++){
            if(mp[i][d[j]]<=nmin){
                nmin=mp[i][d[j]];
                ap[i]=j;
            }
        }
    }
    while(_--){
        long long op,x,y,z;
        scanf("%lld",&op);
        if(op==1){
            scanf("%lld%lld%lld",&x,&y,&z);
            mp[x][y]=mp[y][x]=min(mp[x][y],z);
            for(int i=1;i<=n;i++){
                for(int j=1;j<=n;j++){
                    mp[i][j]=mp[j][i]=min(mp[i][j],min(mp[i][x]+z+mp[y][j],mp[i][y]+z+mp[x][j]));
                }
            }
            for(int i=1;i<=n;i++){
                long long nmin=0x3f3f3f3f3f3f3f3f;
                for(int j=1;j<=k;j++){
                    if(mp[i][d[j]]<=nmin){
                        nmin=mp[i][d[j]];
                        ap[i]=j;
                    }
                }
            }
        }
        if(op==2){
            scanf("%lld",&x);
            d[++k]=x;
            for(int i=1;i<=k;i++){
                mp[d[i]][x]=mp[x][d[i]]=min(mp[d[i]][x],t);
            }
            for(int i=1;i<=n;i++){
                long long nmin=0x3f3f3f3f3f3f3f3f;
                for(int j=1;j<=k;j++){
                    if(mp[i][d[j]]<=nmin){
                        nmin=mp[i][d[j]];
                        ap[i]=d[j];
                    }
                }
            }
            for(int i=1;i<=n;i++){
                for(int j=1;j<=n;j++){
                    mp[i][j]=mp[j][i]=min(mp[i][j],mp[i][ap[i]]+mp[ap[j]][j]+t);
                }
            }
        }
        if(op==3){
            long long sum=0;
            for(int i=1;i<=n;i++){
                for(int j=1;j<=n;j++){
                    if(mp[i][j]<0x3f3f3f3f3f3f){
                        sum+=mp[i][j];
                    }
                }
            }
            printf("%lld\n",sum);
        }
    }
}
```

---

### 题解 12：题解：AT_abc416_e [ABC416E] Development

- 作者：IcyDragon（UID 1178907）
- 发布时间：2025-07-27 09:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9ysbcbx0

## 思路

最短路？动态加边？点数少？那就用 Floyd-Warshall！

每次加一条从 $u$ 到 $v$，边权为 $w$ 的边，我们就用这条边来松弛最短路：枚举两个点 $i,j$，那么它们之间的最短路可以更新为 $i \to u \to v \to j$ 或 $i \to v \to u \to j$，写成式子就是 $d_{i,j} = \min\{d_{i,j},d_{i,u}+w+d_{v,j},d_{i,v}+w+d_{u,j}\}$，更新的时间复杂度为 $O(N^2)$。

但是机场怎么办？我们只需建立一个虚拟节点，并向所有有机场的节点连一条边权为 $\frac{T}{2}$ 的边就行了。

但是这样会涉及精度感人的浮点数计算，所以我们可以把所有边权 $\times 2$，并在查询时 $\div 2$ 解决这个问题。

时间复杂度为 $O(N^3 + QN^2)$，算了一下比较极限，但却只用了 $315 \text{ms}$？

## 代码

[AC 记录](https://atcoder.jp/contests/abc416/submissions/67982522)

```cpp
#include<iostream>
#include<cstring>
#include<vector>
using namespace std;

typedef long long lld;
const lld INF = 0x3f3f3f3f3f3f3f3f;

lld a[510][510],f[510];
int n;

void add(int u,int v,lld w){
	for(int i = 0; i <= n; i++){
		for(int j = 0; j <= n; j++){
			a[i][j] = min(a[i][j],min(a[i][u]+w+a[v][j],a[i][v]+w+a[u][j]));
		}
	}
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int m,k,u,v,q,o;
	lld w,t;
	cin>>n>>m;
	memset(a,0x3f,sizeof a);
	for(int i = 0; i <= n; i++){
		a[i][i] = 0;
	}
	for(int i = 1; i <= m; i++){
		cin>>u>>v>>w;
		a[u][v] = a[v][u] = min(a[u][v],2*w);
	}
	cin>>k>>t;
	for(int i = 1; i <= k; i++){
		cin>>u;
		f[u] = 1;
		a[u][0] = a[0][u] = min(a[u][0],t);
	}
	for(int k = 0; k <= n; k++){
		for(int i = 0; i <= n; i++){
			for(int j = 0; j <= n; j++){
				a[i][j] = min(a[i][j],a[i][k]+a[k][j]);
			}
		}
	}
	for(cin>>q; q--;){
		cin>>o;
		if(o == 1){
			cin>>u>>v>>w;
			add(u,v,2*w);
		}
		else if(o == 2){
			cin>>u;
			if(f[u]){
				continue;
			}
			add(u,0,t);
		}
		else{
			lld s = 0;
			for(int i = 1; i <= n; i++){
				for(int j = 1; j <= n; j++){
					if(a[i][j] != INF){
						s += a[i][j]/2;
					}
				}
			}
			cout<<s<<'\n';
		}
	}
	return 0;
}
```

---

### 题解 13：AT_abc416_e

- 作者：jojo222（UID 1046434）
- 发布时间：2025-07-27 09:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/znvn1uz6

### 题目翻译
AtCoder 国家有 $N$ 座城市，编号从 $1$ 到 $N$，$M$ 条道路和 $K$ 个机场。

第 $i$ 条道路双向连接城市 $A_i$ 和 $B_i$，旅行时间为 $C_i$ 小时。城市 $D_1\dots D_k$ 有机场，可以通过机场在 $T$ 小时内旅行。

按顺序处理 $Q$ 个查询。每个查询有以下三种类型之一：

- `1 x y t` : 建设一条双向连接城市 $x$ 和 $y$、旅行时间为 $t$ 小时的道路。
- `2 x` : 在城市 $x$ 建立了一个机场。
- `3` : 设 $f(x,y)$ 为从城市 $x$ 到城市 $y$ 所需的最少小时数，如果不可达则为 $0$。求 $\sum_{x=1}^N\sum_{y=1}^N f(x,y)$。
### 题解
这是一篇与官方不同的题解。

注意 $N\le 500$、$Q\le 1000$ 和时限，可以想到 $O(N^3+N^2Q)$ 的算法，显然是 [Floyd](https://www.luogu.com.cn/problem/solution/B3647)。

预处理每个点对的最短距离，模版题，$O(N^3)$。

接着考虑每个操作。
1. 建一条连接 $x$ 和 $y$、边权为 $t$ 的双向边。
   更新每个点对 $(i,j)$ 经过这条边的最短距离。时间 $O(N^2)$。
2. 建一些连接 $x$ 和其他机场、边权为 $T$ 的双向边。如果暴力连边的话，每条时间都是 $O(N^2)$ 的，会超时。  
   **注意到这些边有一个点 $x$ 是相同的**，可以先更新 $(i,x)$ 和 $(x,i)$ 经过每一个机场的最短距离，再更新 $(i,j)$ 经过 $x$ 的最短距离。时间 $O(N^2)$。
3. 统计每个点对的最短距离和。所有操作都是动态更新答案的，直接统计即可。时间 $O(N^2)$。

总时间 $O(N^3+QN^2)$，可以通过。[代码](https://atcoder.jp/contests/abc416/submissions/67971254)。

---

### 题解 14：题解：AT_abc416_e [ABC416E] Development

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-07-27 08:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/f11jdxj9

## 题目简述

有 $n$ 个城市，有 $m$ 条无向道路，第 $i$ 条边连接着 $A_i,B_i$ 通过所需的时间为 $C_i$，另有 $k$ 个城市建立了机场，分别是 $D_1,D_2,\dots,D_k$，可以从任意一个拥有机场的城市到另一个有机场的城市，所需时间为 $T$。

接下来有 $q$ 次操作，每次操作为：

+ `1 u v t`：建立一条连接 $u$ 和 $v$ 的无向通道，通过时间为 $t$。

+ `2 u`：在 $u$ 城市建立机场。

+ `3`：求 $\sum_{u=1}^{n} \sum_{v=1}^{n} f(u,v)$，这里 $f(u,v)$ 表示 $u$ 城市到 $v$ 城市所需的最短时间，若不可达则为 $0$。

## 思路

~~赛时脑胡的一个解法。~~

注意到 $n \le 500,q \le 1000$，启示我们可以使用 Floyd 且 $3$ 操作可以暴力 $O(n^2)$ 枚举 $u$ 和 $v$。

我们可以先 $O(n^3)$ 做一遍 Floyd，令 $dis_{u,v}$ 表示 $u$ 城市到 $v$ 城市所需的最短时间

先来解决 $1$ 操作，对于一条即将添加的边 $x \leftrightarrow y$，边权为 $w$，考虑枚举点对 $u$ 和 $v$，计算添加边后对 $dis_{u,v}$ 的影响，显然，如果影响了那么新的最短路一定是一下两者之一：

+ $u \to a \to b \to v$，长度为 $dis_{u,a} + w + dis_{b,v}$。

+ $u \to b \to a \to v$，长度为 $dis_{u,b} + w + dis_{a, v}$。

所以，我们只要用这两条可能得新的最短路去更新原来的 $dis_{u,v}$ 即可，这种想法在 Floyd 中很常见，[比如这道](https://www.luogu.com.cn/problem/P6464)。

那么 $2$ 操作该怎么办呢？如果我们把即将新建机场的 $u$ 和原来有机场的城市之间暴力建边，注意到前文中建边的方法为 $O(n^2)$，单次 $2$ 操作很容易被卡成 $O(n^3)$。

采用建虚拟点优化建图，我们新建虚拟点 $n+1$，当 $u$ 新建机场时就与虚拟点连两条边：

+ $u \to n + 1$，边权为 $0$。

+ $n + 1 \to u$，边权为 $T$。

可以发现，对于两个有机场的城市 $u$ 与 $v$，原本 $u \to v$ 可以花费 $T$ 单位时间，但我们把它拆分成了 $u \to n + 1 \to v$，而且长度不变，这种建虚拟点的 方式又和[这题](https://www.luogu.com.cn/problem/P1983)有点像。

而 $3$ 操作我们直接 $O(n^2)$ 暴力 $u$ 和 $v$ 即可。

## 复杂度分析

+ 时间复杂度：Floyd 预处理 $dis$ 数组 $O(n^3)$，任意一种操作我们都用 $O(n^2)$ 解决，总复杂度 $O(n^3 + n^2q)$。

+ 空间复杂度：$O(n^2)$。

~~逝逝你谷新渲染。~~

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;

const int MAXN = 5e2 + 5;
const ll INF = 1e18;

int n, m, k, T, q;
ll dis[MAXN][MAXN];

void AddEdge(int x, int y, int w){//建一条 u -> v 的单向边，实现时可以将双向边拆为单向边
  for(int u = 1; u <= n + 1; u++){
    for(int v = 1; v <= n + 1; v++){
      dis[u][v] = min(dis[u][v], dis[u][x] + dis[y][v] + w);
    }
  }
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m;
  for(int i = 1; i <= n + 1; i++){
    for(int j = 1; j <= n + 1; j++){
      dis[i][j] = i == j ? 0 : INF;
    }
  }
  for(int i = 1, u, v, w; i <= m; i++){
    cin >> u >> v >> w;
    dis[u][v] = min(dis[u][v], (ll)w);
    dis[v][u] = min(dis[v][u], (ll)w);
  }
  for(int k = 1; k <= n; k++){//Floyd
    for(int i = 1; i <= n; i++){
      for(int j = 1; j <= n; j++){
        dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j]);
      }
    }
  }
  cin >> k >> T;
  for(int i = 1, u; i <= k; i++){
    cin >> u;
    AddEdge(u, n + 1, 0);
    AddEdge(n + 1, u, T);
  }
  cin >> q;
  for(int i = 1, op, u, v, w; i <= q; i++){
    cin >> op;
    if(op == 1){
      cin >> u >> v >> w;
      AddEdge(u, v, w);
      AddEdge(v, u, w);
    }else if(op == 2){
      cin >> u;
      AddEdge(u, n + 1, 0);
      AddEdge(n + 1, u, T);
    }else{
      ll ans = 0;
      for(int u = 1; u <= n; u++){
        for(int v = 1; v <= n; v++){
          if(dis[u][v] != INF) ans += dis[u][v];
        }
      }
      cout << ans << '\n';
    }
  }
  return 0;
}
``````

---

### 题解 15：题解：AT_abc416_e [ABC416E] Development

- 作者：zyk_mod998244353（UID 962682）
- 发布时间：2025-07-27 08:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9n7j2p97

# 题意简述
给你 $n$ 点 $m$ 边的带权无向图，有 $k$ 个点是机场，机场两两连边，边权均为 $t$。给 $q$ 次操作，操作一增加一条边，操作二增加一个机场，操作三查询所有点之间的最短路径长度和，若没有路径看作长度为 $0$。$1 \leq n \leq 500$，$0 \leq m \leq 10^5$，$1 \leq q \leq 1000$。

# 解题思路
首先注意到 $n \leq 500$ 和 Atcoder 评测机飞快这两点，可以知道允许 $O(n^3)$ 的最短路算法，也就是 Floyd 算法。

所以我们可以暴力连边（最多 $\frac{n(n-1)}{2}$ 条），然后跑 Floyd。

对于修改操作，暴力修改是 $O(qn^3)$ 的，但是注意到我们的操作一增加的边只与 $u,v$ 有关，所以我们可以分别以 $u,v$ 为中转点，跑 $O(n^2)$ 的松弛。

对于操作二，似乎暴力 $O(n)$ 连边再松弛需要 $O(n^3)$。但是我们可以进行一个优化：增加虚拟结点 $0$，让所有机场和虚拟结点连边，机场到虚拟结点的路径长 $0$，虚拟结点到机场的路径长 $t$。这样我们可以看作 $u,0$ 两点连边了，和操作一一样的方式，就能 $O(n^2)$ 松弛。

操作三没啥好说的，$O(n^2)$ 爆算就行，注意没有路径时候看作长度 $0$。

## 代码展示

思路清晰，代码其实非常好写。

AC code:
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll INF=0x3f3f3f3f3f3f3f3f;
ll n,m,s,t,q,op,u,v,w,ans;
vector<ll> d;
bool air[505];
ll gra[505][505],dist[505][505];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	memset(dist,0x3f,sizeof(dist));
	cin>>n>>m;
	for(ll i=0;i<=n;i++) dist[i][i]=0;
	for(ll i=1;i<=m;i++){
		cin>>u>>v>>w;
		dist[u][v]=min(w,dist[u][v]);
		dist[v][u]=min(w,dist[v][u]);
	}
	cin>>s>>t;
	for(ll i=1;i<=s;i++){
		cin>>u;
		if(air[u]) continue;
		air[u]=true;
		dist[0][u]=min(t,dist[0][u]);
		dist[u][0]=min(0ll,dist[u][0]);
	}
	for(ll k=0;k<=n;k++) for(ll i=0;i<=n;i++) for(ll j=0;j<=n;j++) dist[i][j]=min(dist[i][k]+dist[k][j],dist[i][j]);
	cin>>q;
	while(q--){
		cin>>op;
		if(op==1){
			cin>>u>>v>>w;
			dist[u][v]=min(w,dist[u][v]);
			dist[v][u]=min(w,dist[v][u]);
			for(ll i=0;i<=n;i++) for(ll j=0;j<=n;j++) dist[i][j]=min(dist[i][u]+dist[u][j],dist[i][j]);
			for(ll i=0;i<=n;i++) for(ll j=0;j<=n;j++) dist[i][j]=min(dist[i][v]+dist[v][j],dist[i][j]);
		}
		else if(op==2){
			cin>>u;
			v=0,w=t;
			dist[u][v]=min(0ll,dist[u][v]);
			dist[v][u]=min(w,dist[v][u]);
			for(ll i=0;i<=n;i++) for(ll j=0;j<=n;j++) dist[i][j]=min(dist[i][u]+dist[u][j],dist[i][j]);
			for(ll i=0;i<=n;i++) for(ll j=0;j<=n;j++) dist[i][j]=min(dist[i][v]+dist[v][j],dist[i][j]);
		}
		else{
			ans=0;
			for(ll i=1;i<=n;i++) for(ll j=1;j<=n;j++) ans+=(dist[i][j]==INF?0:dist[i][j]);
			cout<<ans<<'\n';
		}
	}
	return 0;
}
```

---

### 题解 16：题解：AT_abc416_e [ABC416E] Development

- 作者：DarkShadow（UID 561833）
- 发布时间：2025-07-27 08:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1l0yy5jp

## 思路分析：

首先可以发现，如果我们每一次操作都重新算一遍所有的最短路是会超时的，所以我们可以考虑用 floyd 算最短路，每次修改再用修改的这条边更新最短路。

然后再考虑机场该怎么处理。显然我们不能在这些有机场的城市间两两建边，而这些边的权值都是相同的，所以我们可以在这些点和 $0$ 之间建边，把机场到 $0$ 的长度设为 $T$，把 $0$ 到机场的长度设为 $0$，这样就可以 $O(N^2)$ 地修改了。

时间复杂度 $O(QN^2)$。

## 完整代码：

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
int n,m,K,T,d[505];
ll dis[505][505],ans;
const ll INF=1e15;
int main(){
	scanf("%d%d",&n,&m);
	int a,b,c,x;
	for(int i=0;i<=n;i++)
		for(int j=0;j<=n;j++)
			if(i!=j)  dis[i][j]=INF;
	for(int i=1;i<=m;i++){
		scanf("%d%d%d",&a,&b,&c);
		dis[a][b]=min(dis[a][b],1ll*c),dis[b][a]=min(dis[b][a],1ll*c);
	}
	scanf("%d%d",&K,&T);
	for(int i=1;i<=K;i++)
		scanf("%d",&d[i]);
	for(int i=1;i<=K;i++)
		dis[d[i]][0]=T,dis[0][d[i]]=0;
	for(int k=0;k<=n;k++)
		for(int i=0;i<=n;i++)
			for(int j=0;j<=n;j++)
				dis[i][j]=min(dis[i][j],dis[i][k]+dis[k][j]);
	int q;
	scanf("%d",&q);
	while(q--){
		scanf("%d",&a);
		if(a==1){
			scanf("%d%d%d",&b,&c,&x);
			dis[b][c]=min(dis[b][c],1ll*x),dis[c][b]=min(dis[c][b],1ll*x);
			for(int i=0;i<=n;i++)
				for(int j=0;j<=n;j++)
					dis[i][j]=min({dis[i][j],dis[i][b]+dis[b][c]+dis[c][j],dis[i][c]+dis[c][b]+dis[b][j]});
		}
		if(a==2){
			scanf("%d",&x);
			dis[x][0]=T,dis[0][x]=0;
			for(int i=0;i<=n;i++)
				for(int j=0;j<=n;j++)
					dis[i][j]=min({dis[i][j],dis[i][0]+dis[0][x]+dis[x][j],dis[i][x]+dis[x][0]+dis[0][j]});
			d[++K]=x;
		}
		if(a==3){
			ans=0ll;
			for(int i=1;i<=n;i++)
				for(int j=1;j<=n;j++)
					if(dis[i][j]!=INF)  ans+=dis[i][j];
			printf("%lld\n",ans);
		}
	}
	return 0;
}
```

---

### 题解 17：题解：AT_abc416_e [ABC416E] Development

- 作者：songge888（UID 911013）
- 发布时间：2025-07-27 07:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/63a3uh87

### 题意

A 国有 $n$ 座城市，$m$ 条双向道路，每条道路连接两个城市并有一定的通行时间。有 $k$ 个城市设有机场，任意两个有机场的城市之间可在 $t$ 小时内到达。

接下来有 $q$ 次操作：

1. 添加一条道路。
2. 新增一个机场。
3. 询问所有城市对之间的最短路径总和。

### 题解

注意到 $n \le 500,q\le 1000$，也就是说大概可以接受每次询问 $O(n^2)$。

一开始输入完整张图后，可以先跑一遍 Floyd，对于机场，先不考虑两两连边，而是把所有机场先存到一个数组里。

接下来处理操作：

1. 让我们先考虑普通的 Floyd 的实现，分别枚举 $k,i,j$，以 $k$ 为中间节点转移。

   现在可以把给出的边 $(u,v,w)$ 当作那个 $k$，原本是 $i \to k \to j$ 转移，现在变为 $i \to u \to v \to j$ 或者是 $i \to v \to u \to j$。

2. 把新增的机场存起来。

3. 枚举 $i,j$，则 $i \to j$ 的最短距离有两种情况：

   + 不使用机场，则就是刚才用 Floyd 求出的答案。
   + 使用机场，先记录每个点与它最近的机场 $d_i$，最后的答案就是 $i \to d_i+t+d_j \to j$。

时间复杂度 $O(qn^2)$。

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define double long double
#define bug cout<<"___songge888___"<<'\n';
using namespace std;
int n,m;
int k,t,q;
vector<int> d;
int dis[555][555];
int di[555];
void add(int u,int v,int o){
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(dis[i][u]+o+dis[v][j]<dis[i][j]){
                dis[i][j]=dis[i][u]+o+dis[v][j];
            }
        }
    }
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>m;
    memset(di,0x3f,sizeof di);
    memset(dis,0x3f,sizeof dis);
    for(int i=1;i<=n;i++){
        dis[i][i]=0;
    }
    for(int i=1;i<=m;i++){
        int u,v,w;
        cin>>u>>v>>w;
        dis[u][v]=dis[v][u]=min(dis[u][v],w);
    }
    cin>>k>>t;
    for(int i=1;i<=k;i++){
        int x;
        cin>>x;
        d.push_back(x);

    }
    for(int k=1;k<=n;k++){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n;j++){
                if(dis[i][k]+dis[k][j]<dis[i][j]){
                    dis[i][j]=dis[i][k]+dis[k][j];
                }
            }
        }
    }
    cin>>q;
    while(q--){
        int op;
        cin>>op;
        if(op==1){
            int u,v,w;
            cin>>u>>v>>w;
            add(u,v,w);
            add(v,u,w);
        }
        else if(op==2){
            int x;
            cin>>x;
            d.push_back(x);
        }
        else{
            int ans=0;
            for(int i=1;i<=n;i++){
            
                for(auto j:d){
                    di[i]=min(di[i],dis[i][j]);
                }
            }
            
            for(int i=1;i<=n;i++){
                for(int j=1;j<=n;j++){
                    int pos=dis[i][j];
                    if(d.size()){
                        dis[i][j]=min(dis[i][j],di[i]+t+di[j]);
                    }
                    if(dis[i][j]<0x3f3f3f3f3f3f3f3f){
                        ans+=dis[i][j];
                    }
                }
            }
            cout<<ans<<'\n';
        }
    }
    return 0;
}
```

[提交记录](https://atcoder.jp/contests/abc416/submissions/67954469)

---

### 题解 18：Solution AT_abc416_e [ABC416E] Development

- 作者：UniGravity（UID 582360）
- 发布时间：2025-07-27 10:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/w7a2b7oe

由于数据较小，询问时可以直接找出 $N^2$ 个点对的距离和加起来。

先考虑没有飞机场时如何维护。首先 Floyd 跑出两两距离，加入一条边时直接枚举所有点对，钦定它们的路径走这条边然后更新距离即可。

考虑飞机场的贡献。发现 $x,y$ 间移动只存在两种方式：

* 直接走陆路到达。
* $x$ 走到距离其最近的飞机场，然后飞到距离 $y$ 最近的飞机场再走过去。

维护 $f_i$ 表示 $i$ 最近飞机场的距离。进行修改时容易平方维护。

时间复杂度 $O((N+Q)N^2)$。[代码](https://atcoder.jp/contests/abc416/submissions/67944439)。

---

### 题解 19：题解：AT_abc416_e [ABC416E] Development

- 作者：_System_TSK_（UID 1990411）
- 发布时间：2026-01-19 22:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sq2y5bon

# AT_abc416_e 题解
蒟蒻的第二篇题解，求过。
### 
### 题意
AtCoder 国有 $N$ 个城市（编号 $1$ 到 $N$）、$M$ 条道路和 $K$ 个机场。第 $i$ 条道路连接城市 $A_i$ 和 $B_i$，双向通行，耗时 $C_i$。机场位于城市 $D_1, \dots, D_K$，有机场的城市之间可以互相直达，耗时 $T$。有 $Q$ 次操作，类型如下：

在城市 $x$ 和 $y$ 之间新建一条通行时间为 $t$ 的双向道路。

在城市 $x$ 新建一个机场。

设 $f(x,y)$ 为城市 $x$ 到 $y$ 的最短时间（不可达为 $0$），需要计算 $\sum_{x=1}^N \sum_{y=1}^N f(x,y)$。

解题思路
由于 $N \leq 500$，我们可以使用 Floyd-Warshall 算法的动态维护版本。

核心思想
初始状态：读入道路信息，运行一次完整的 Floyd 算法得到初始全源最短路。

动态维护：

加边操作：如果新边更短，更新边权，然后以两端点为中间点更新最短路。

添加机场：更新该城市与所有现有机场城市的距离为 $T$（取最小值），然后以该城市为中间点更新最短路。

查询：遍历所有点对，累加可达距离。

时间复杂度分析
初始 Floyd：$O(N^3) = 500^3 = 1.25 \times 10^8$。

每次操作：$O(N^2) = 500^2 = 2.5 \times 10^5$。

总操作数：$Q \leq 1000$，总复杂度约 $3.75 \times 10^8$，在 C++ 中可以接受。
### 
### 代码
### 

```cpp

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 505;
const ll INF = 1e18;

int n, m, k, q;
ll t;
ll dis[N][N];
bool ap[N];
int air[N], acnt;

void update(int k) {
    for (int i = 1; i <= n; i++) {
        if (dis[i][k] == INF) continue;
        for (int j = 1; j <= n; j++) {
            if (dis[k][j] == INF) continue;
            if (dis[i][j] > dis[i][k] + dis[k][j])
                dis[i][j] = dis[i][k] + dis[k][j];
        }
    }
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++)
            dis[i][j] = (i == j) ? 0 : INF;
    
    for (int i = 1; i <= m; i++) {
        int a, b, c;
        cin >> a >> b >> c;
        if (dis[a][b] > c) {
            dis[a][b] = c;
            dis[b][a] = c;
        }
    }
    
    for (int k = 1; k <= n; k++) update(k);
    
    cin >> k >> t;
    for (int i = 1; i <= k; i++) {
        int d;
        cin >> d;
        if (!ap[d]) {
            ap[d] = 1;
            air[++acnt] = d;
            for (int j = 1; j < acnt; j++) {
                int y = air[j];
                if (dis[d][y] > t) {
                    dis[d][y] = t;
                    dis[y][d] = t;
                }
            }
            update(d);
        }
    }
    
    cin >> q;
    while (q--) {
        int op;
        cin >> op;
        if (op == 1) {
            int x, y, tv;
            cin >> x >> y >> tv;
            if (dis[x][y] > tv) {
                dis[x][y] = tv;
                dis[y][x] = tv;
                update(x);
                update(y);
            }
        } else if (op == 2) {
            int x;
            cin >> x;
            if (!ap[x]) {
                ap[x] = 1;
                air[++acnt] = x;
                for (int i = 1; i < acnt; i++) {
                    int y = air[i];
                    if (dis[x][y] > t) {
                        dis[x][y] = t;
                        dis[y][x] = t;
                    }
                }
                update(x);
            }
        } else {
            ll ans = 0;
            for (int i = 1; i <= n; i++)
                for (int j = 1; j <= n; j++)
                    if (dis[i][j] < INF)
                        ans += dis[i][j];
            cout << ans << '\n';
        }
    }
    
    return 0;
}
```

### 注意
使用 long long 存储距离，防止溢出（赛时我就炸了）。

机场之间的边权为 $T$，但需与现有道路取最小值。

同一个城市可以多次建机场，重复添加时忽略。

每次更新边权后，只需以相关城市作为中间点更新最短路，无需重新运行完整 Floyd。

---

### 题解 20：题解：AT_abc416_e [ABC416E] Development

- 作者：lnquoein（UID 1278204）
- 发布时间：2025-11-22 10:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e78x4lw1

[题目-[ABC416E] Development](https://www.luogu.com.cn/problem/AT_abc416_e)  
题目大意：一张图有 $n$ 个节点和 $m$ 条无向边，边权为 $m_i$，其中有 $k$ 个特殊节点，每个特殊节点间有一条边权为 $T$ 的无向边。问 $\sum_{x=1}^{N}\sum_{y=1}^{N}f(x,y)$。（其中 $f(x,y)$ 代表从 $x$ 城市到 $y$ 城市的最短路）。

很显然这道题和最短路密切相关 ~~（没有什么乱搞成分）~~，又因为需要求全源最短路，看眼数据范围只到 $0 \le n \le 500$，可以放心选择floyd。但显然不能每次操作都重新建图（时间复杂度来到 $O(Qn^3)$）。那么我们该怎么办呢 OvO？  
既然每次添加的长度都相同，那么我们不妨**假设每一次建设飞机场都相当于连接到一个“中心节点”**（当然这个点是不存在的），这样每次建设飞机场都转换成了新建一条边，就很好实现了，时间复杂度在 $O(Qn^2)$，可以接受。  
代码实现。
```cpp
#include<bits/stdc++.h>
using namespace std;
int floyd[505][505];
int main(){
    int n,m,Q,T;
    cin>>n>>m;
    for(int i=1;i<=n+1;i++)
    for(int j=1;j<=n+1;j++)
    if(i!=j)floyd[i][j]=1e18;
    while(m--){
        int u,v,w;
        cin>>u>>v>>w;
        w*=2;
        floyd[u][v]=min(floyd[u][v],w);
        floyd[v][u]=min(floyd[v][u],w);
    }
    cin>>m>>T;
    while(m--){
        int u=n+1,v,w=T;
        cin>>v;
        floyd[u][v]=min(floyd[u][v],w);
        floyd[v][u]=min(floyd[v][u],w);
    }
    for(int k=1;k<=n+1;k++)
    for(int i=1;i<=n+1;i++)
    for(int j=1;j<=n+1;j++)
    floyd[i][j]=min({floyd[i][j],floyd[i][k]+floyd[k][j]});
    cin>>Q;
    while(Q--){
        int op;
        cin>>op;
        if(op==1){
        	int u,v,w;
            cin>>u>>v>>w;
        	w*=2;
            for(int j=1;j<=n+1;j++)
            for(int k=j+1;k<=n+1;k++)
            floyd[k][j]=floyd[j][k]=min({floyd[j][k],
            floyd[j][u]+floyd[v][k]+w,floyd[j][v]+floyd[u][k]+w});
        }else if(op==2){
            int u=n+1,v,w=T;
            cin>>v;
            for(int j=1;j<=n+1;j++)
            for(int k=j+1;k<=n+1;k++)
            floyd[k][j]=floyd[j][k]=min({floyd[j][k],
            floyd[j][u]+floyd[v][k]+w,floyd[j][v]+floyd[u][k]+w});
        }else{
            int ans=0;
            for(int i=1;i<=n;i++)
            for(int j=1;j<=n;j++)
            if(floyd[i][j]!=1e18)
            ans+=floyd[i][j];
            cout<<ans/2<<endl;
        }
    }
    return 0;
}
```

---

### 题解 21：题解：AT_abc416_e [ABC416E] Development

- 作者：Meng_Xiangyu（UID 1433474）
- 发布时间：2025-07-27 10:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fmy2haal

赛后两分钟做出来的，心态爆炸了，故来这里写篇题解。

# 题意

给定一个无向带权图，$n\le 500,m\le 1\times 10^5$，同时点上可能有标记，所有有标记的点可以通过 $k$ 的边权互相到达。$q(1 \le q \le 1000)$ 次操作，要求支持实时加边、实时打标记和求值，值如下：

- 用 $f_{i,j}$ 表示 $i,j$ 两点之间的最短路，若两点无法相互到达就为 $0$，求 $\sum_{i=1}^{n}\sum_{j=1}^{n}f_{i,j}$。

# 思考

这是本蒟蒻的思考过程以及一些东西的推导，可能能帮到你。

首先，看到标记的点能互相到达一眼建虚点，如图所示（绘制技术有限，勿喷，感谢！）：

![](https://cdn.luogu.com.cn/upload/image_hosting/8j1zs4cv.png)

建虚点之后，当我们需要将点打标记时，只需要从点上连一条边权为 $k$ 的边到虚点，再从虚点连一条边到这个点就好了。尽管无向图变成了有向图，但是实时打标记和点的初始标记问题也就解决了。

之后，我很快就想到了 Floyd。但是我需要加边，怎么办？没事，先跑一遍。

然后我边遇到了瓶颈。我坐在电脑前，静静的思考着，但是我的思维早已卷起了惊涛骇浪。

怎么办？我思索着。我先考虑了 Johnson，但是显然没有什么进展。然后我又开始思考 Floyd 的本质，就是将每个点去尝试加入到其他点的最短路里去，但是我们需要加边，怎么办？

就差一步！

我们加入 ${u,v,w}$ 这条带权 **有向** 边后，考虑对于每个点对 $(i,j)$，我们尝试将这两个点的最短路设为 $f_{i,u}+w+f_{v,j}$，取一下 min 就好了。

但是比赛时呢？

在比赛时，我的思考还放在题面给的无向图上，所以，那个关键的式子 $f_{i,u}+w+f_{v,j}$ 变成了 $\min(f_{i,u}+w+f_{v,j},f_{j,u}+w+f_{v,j})$，并且这个错误在比赛时并没有被调出来。

当那比赛后的评测记录上赫然出现 AC 二字时，我感觉心头一震，眼前一阵晕眩。这已经是第多少次了？

我还清晰地记得，在上个星期六，我在比赛后 5min AC 了 F；我还清晰地记得，在我和 2huk Duel 的时候，我和他对线了三个题，打出了 0:3 的“光辉”战绩。今天，这个问题又出现了！

等什么时候，我的码力能和我的脑力协调起来。

切回正题，接下来是整个题目的正解。

# 正解

1. 先建立一个虚点，对于所有打标记的点，向这个虚点连一条长度为 $t$ 的边，从虚点向这些点连长度为 $0$ 的边；
2. 在图上跑一遍 Floyd，求出初始的最短路，时间复杂度 $O(n^3)$；
3. 对于每次加边操作，枚举每两个点，尝试用这条边更新这两个点；对于每次询问，暴力求即可，时间复杂度 $O(n^2q)$。

最后总时间复杂度 $O(n^3+n^2q)$，可以通过本题。

# AC 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define endl '\n'
#define int long long
#define fir first
#define sec second
#define fst ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
const int N=1e3+5,INF=0x3f3f3f3f3f3f3f3f;
int ans=0;

int n,m,k,t;
int q;
int f[N][N];

void add(int u,int v,int w){
	if(f[u][v]<=w)return;
	f[u][v]=w;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			if(i==j)continue;
			int num=f[i][u]+w+f[v][j];
			if(num<f[i][j])f[i][j]=num;
		}
	}
}

signed main(){
	cin >> n >> m;
	n++;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			f[i][j]=INF;
			if(i==j)f[i][j]=0;
		}
	}
	for(int i=1;i<=m;i++){
		int u,v,w;
		cin >> u >> v >> w;
		f[u][v]=min(f[u][v],w);
		f[v][u]=min(f[u][v],w);
	}
	cin >> k >> t;
	for(int i=1;i<=k;i++){
		int x;
		cin >> x;
		f[x][n]=t;
		f[n][x]=0;
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			for(int k=1;k<=n;k++){
				f[j][k]=min(f[j][i]+f[i][k],f[j][k]);
			}
		}
	}
	int q;
	cin >> q;
	while(q--){
		int op;
		cin >> op;
		if(op==1){
			int u,v,w;
			cin >> u >> v >> w;
			add(u,v,w);
			add(v,u,w);
		}else if(op==2){
			int x;
			cin >> x;
			add(x,n,t);
			add(n,x,0);
		}else{
			int res=0;
			for(int i=1;i<n;i++){
				for(int j=1;j<n;j++){
					if(f[i][j]!=INF)res+=f[i][j];
				}
			}
			cout << res << endl;
		}
	}
	return 0;
}
```

# 花絮

这个人因为将 $1\times 10^5$ 写成了 $1e5$ 所以题解被打回了一次。

---

### 题解 22：题解：AT_abc416_e [ABC416E] Development

- 作者：XiaoZi_qwq（UID 527070）
- 发布时间：2025-07-27 19:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/962ihjn6

# 题解：[ABC416E] Development

## 简要题意

初始给定一张 $n$ 个点 $m$ 条边的**无向图**，其中有 $K$ 个城市有机场，可以花费 $T$ 的代价从一个有机场的城市到另一个有机场的城市。有 $Q$ 次询问，每次询问可能会要求加边、添加机场和求 $\large \sum \limits_{i=1}^{n}\sum \limits_{j=1}^{n} dis(i,j)$，其中 $dis(i,j)$ 表示 $i$ 号城市和 $j$ 号城市间的最短路长度，如果不连通则为 $0$。有多组数据。

数据范围：$k \le n\le 500$，$m \le 10^5$，$q \le 10^3$。

## 分析

本题的难点在于怎么支持加边后维护最短路和刻画”飞机“这类道路。

对于第一个难点，我们发现加入一条边 $(u,v)$ 后，两点间最短路会发生变化，当且仅当**新的最短路通过新加的边**。因此我们可以先用 Floyd 预处理两点间最短路，在加边时只需要枚举两点，新的最短路距离就是两点分别到 $u,v$ 的距离加上新边的边长，时间复杂度 $O(n^2)$。

对于第二个难点，这有一个经典 Trick：**当满足某些条件的两点可以通过某种方式任意互达时，可以新开一个点，满足条件的点向其连边权为代价的边，其向满足条件的点连边权为 $0$ 的边**。具体地，我们可以开一个新点”天空“，每一个有机场的城市向天空连一条边权为 $T$ 的有向边，同时天空向每一个有机场的城市连一条边权为 $0$ 的有向边。新建机场的操作可以被转换为两次连边操作，时间复杂度同上。

对于询问直接 $O(n^2)$ 统计即可。

总时间复杂度为 $O(n^3+qn^2)$，空间复杂度为 $O(n^2)$

## 代码

```c++
#include<bits/stdc++.h>
#define inf 0x3f3f3f3f
#define Inf (1ll<<60)
#define For(i,s,t) for(int i=s;i<=t;++i)
#define Down(i,s,t) for(int i=s;i>=t;--i)
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
inline int min(int x,int y){return x<y?x:y;}
inline int max(int x,int y){return x>y?x:y;}
inline ll min(ll x,ll y){return x<y?x:y;}
inline ll max(ll x,ll y){return x>y?x:y;}
inline int read(){
    register int x=0,f=1;
    char c=getchar();
    while(c<'0' || '9'<c) f=(c=='-')?-1:1,c=getchar();
    while('0'<=c && c<='9') x=(x<<1)+(x<<3)+c-'0',c=getchar();
    return x*f;
}
void write(int x){
    if(x>=10) write(x/10);
    putchar(x%10+'0');
}
const int N=550;
int n,m,q,cnt;
ll tr[N][N],cost;
bool mat[N];
void solve1(int u,int v,ll w){
    if(tr[u][v]<=w) return;
    tr[u][v]=w;
    For(i,1,n+1)
        For(j,1,n+1)
            tr[i][j]=min(tr[i][u]+tr[u][v]+tr[v][j],tr[i][j]);
}
ll solve2(){
    ll ans=0;
    For(i,1,n)
        For(j,1,n)
            ans+=(tr[i][j]==tr[0][0]?0:tr[i][j]);
    return ans;
}
int main()
{
    n=read(),m=read();
    int u,v;
    ll w;
    memset(tr,inf,sizeof(tr));
    For(i,1,m) u=read(),v=read(),w=read(),tr[u][v]=tr[v][u]=min(tr[u][v],w);
    cnt=read(),cost=read();
    For(i,1,cnt) u=read(),mat[u]=true,tr[n+1][u]=0,tr[u][n+1]=cost;
    For(i,1,n+1) tr[i][i]=0;
    For(k,1,n+1)
        For(i,1,n+1)
            For(j,1,n+1)
                tr[i][j]=min(tr[i][k]+tr[k][j],tr[i][j]);
    int opt,v1,v2;
    ll v3;
    q=read();
    For(i,1,q){
        opt=read();
        if(opt==1)
            v1=read(),v2=read(),v3=read(),solve1(v1,v2,v3),solve1(v2,v1,v3);
        else if(opt==2)
            v1=read(),mat[v1]=true,solve1(v1,n+1,cost),solve1(n+1,v1,0);
        else if(opt==3)
            printf("%lld\n",solve2());
    }
    return 0;
}
```

---

### 题解 23：AT_abc416_e [ABC416E] Development 题解

- 作者：TangyixiaoQAQ（UID 1222486）
- 发布时间：2025-07-31 14:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z1goueos

# 题意简析

给你一个 $N$ 个节点 $M$ 条边的无向图，边有边权。

有 $K$ 个机场，其中任意两个相连都有一条边权为 $T$ 的边。

$Q$ 次操作：
1. 加一条边。
2. 将某个点变为机场。
3. 询问所有节点对的路径的最短路径和。

# 思路解析

题目要我们维护一个动态图，最特殊的是有两种边：普通的边和机场。

显然机场更为特殊，如何处理呢？

要我们输出答案的是操作 3。

对于每个操作 3，计算所有城市对 $(i,j)$ 的最小路径时，考虑两种可能：

- 只通过公路，维护为 $dis[i][j]$。

- 通过机场：从 $i$ 到最近机场，机场间转移，再到 $j$，维护为 $air\_dis[i] + T + air\_dis[j]$，其中 $air\_dis$ 表示各点经由普通公路到机场的最短距离。

就要维护两个数组，$dis$ 和 $air\_dis$。

---

再看剩下的两个操作。

对于每个操作 1：

- 更新 $dis$：用新边松弛所有城市对的最短路径。

- 重新计算每个城市的 $air\_dis$。

对于每个操作 2：

- 将城市加入机场集合。

- 更新该城市的机场距离为 $0$，更新其他城市的机场距离。

## 时间复杂度
初始化：Floyd，$O(N^3)$。

每次操作：

1. $O(N^2)$ 用于更新 $dis$，重新计算 $air\_dis$。

2. $O(N)$ 更新 $air\_dis$。

3. $O(N^2)$ 计算所有城市对的最短路径和。

总复杂度 $O(N^3 + QN^2)$，由于 $N \le 500$ 且 $Q \le 1000$，加上 Atcoder 的神机，可以通过此题。

# 后记

1. 同一对城市之间可以建多条道路，同一城市也可以建多个机场。
2. 十年 OI 一场空，不开 `long long` 见祖宗。
3. ~~还是挺暴力的。~~

---

### 题解 24：题解：AT_abc416_e [ABC416E] Development

- 作者：LittleChasa（UID 711031）
- 发布时间：2025-07-27 14:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nklh054u

闲话：本人认为询问数是 $m$，本算法会超时，并成功地在赛时最后十五分钟时意识到了这一点，好在没咋挂，最后五分钟通过了这道题目。

观察题目，考虑没有机场和操作二。显然可以跑一遍 Floyd，然后用 $n^2$ 复杂度加边。

Floyd 的 $n^2$ 复杂度加边方式：显然，只有连接了新边的点才有可能成为新的 $f_{i,j}$ 更新的中转点，所以直接将 Floyd 的 $k$ 改成连接了新边的两个点即可。

接下来考虑机场，容易想到可以建一个新点 $i$，将每个 $D_x$ 连接到 $i$，边权为 $0$，再将 $i$ 连接到 $D_x$，边权为 $T$。然后就变成了 $n^2$ 复杂度加边了。

注意重边，不仅在读入时，也在询问时。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,q;
int f[1001][1001],jc,TT;
int ans;
main(){
	memset(f,0x1f,sizeof f);
	cin>>n>>m;
	for(int i=1;i<=n+1;i++)f[i][i]=0;
	for(int i=1;i<=m;i++){
		int x,y,z;
		cin>>x>>y>>z;
		f[x][y]=min(f[x][y],z);
		f[y][x]=min(f[y][x],z);
	}
	cin>>jc>>TT;
	while(jc--){
		int x;
		cin>>x;
		f[x][n+1]=min(0ll,f[x][n+1]);
		f[n+1][x]=min(TT,f[n+1][x]);
	}
	n++;
	for(int k=1;k<=n;k++){
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				f[i][j]=min(f[i][j],f[i][k]+f[k][j]);
			}
		}
	}
	cin>>q;
	while(q--){
		int opt;
		cin>>opt;
		if(opt==1){
			int fi,se,lds;
			cin>>fi>>se>>lds;
			f[fi][se]=min(lds,f[fi][se]);
			f[se][fi]=min(lds,f[fi][se]);
			for(int i=1;i<=n;i++){
				for(int j=1;j<=n;j++){
					f[i][j]=min(f[i][j],f[i][fi]+f[fi][j]);
				}
			}
			for(int i=1;i<=n;i++){
				for(int j=1;j<=n;j++){
					f[i][j]=min(f[i][j],f[i][se]+f[se][j]);
				}
			}
		}
		if(opt==2){
			int fi,se;
			cin>>fi;
			se=n;
			f[n][fi]=min(TT,f[n][fi]);
			f[fi][n]=0;
			for(int i=1;i<=n;i++){
				for(int j=1;j<=n;j++){
					f[i][j]=min(f[i][j],f[i][fi]+f[fi][j]);
				}
			}
			for(int i=1;i<=n;i++){
				for(int j=1;j<=n;j++){
					f[i][j]=min(f[i][j],f[i][se]+f[se][j]);
				}
			}
		}
		if(opt==3){
			ans=0;
			for(int i=1;i<n;i++){
				for(int j=1;j<n;j++){
					if(f[i][j]!=0x1f1f1f1f1f1f1f1fll)
					ans+=f[i][j];
				}
			}
			cout<<ans<<endl;
		}
	}
}
```
[AC记录](https://atcoder.jp/contests/abc416/submissions/67967177)

---

### 题解 25：题解：AT_abc416_e [ABC416E] Development

- 作者：ast123（UID 680628）
- 发布时间：2025-07-30 20:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5f7es8p4

# [题目传送门（Atcoder）](https://atcoder.jp/contests/abc416/tasks/abc416_e)

可能是我太菜了，连 `floyd` 算法怎么维护加无向边都不知道，再加上貌似没有一篇题解讲如何证明正确性，所以写一下怎么证明这个东西。

首先看数据范围和设问，$N\le 500$，给定一些加边和询问的操作，加边可能要加 $O(N)$ 条边，询问要求 $\sum_{i=1}^{N}\sum_{j=1}^{N} dis(i,j)$，不难想到用 `floyd` 维护全源最短路，至于加机场的操作，我们可以开一个虚点 $N+1$ 表示中转点，在 $x$ 建机场转化为建一条从 $x$ 到 $N+1$，边权为 $T$ 的有向边和从 $N+1$ 到 $x$，边权为 $0$ 的有向边。然后，考虑如何加入边 $(u,v,dis(u,v))$。枚举起点 $i$ 和终点 $j$，用 $dis(i,u)+dis(u,v)+dis(v,j)$ 和 $dis(i,v)+dis(v,u)+dis(u,j)$ 更新 $dis(i,j)$ 即可。

接着，考虑为什么这样更新是正确的，参考 [OI WiKi](https://oiwiki.org/graph/shortest-path/#floyd-%E7%AE%97%E6%B3%95) 上给出的关于第一位对结果无影响的证明，我们可以用加点类比加边的操作。以 $dis(i,v)+dis(v,u)+dis(u,j)$ 为例，用 $(u,v)$ 更新 $dis(i,v)$ 和 $dis(u,j)$ 时为例，因为更新时我们有 $dis(u,j)=\min(dis(u,j),dis(u,u)+dis(u,v)+dis(v,j),dis(i,v)=\min(dis(i,v),dis(i,u)+dis(u,v)+dis(v,v)$，所以假如 $dis(i,v)$ 或 $dis(u,j)$ 使用了 $(u,v,dis(u,v))$ 来更新，因为会重复使用一条边，所以答案一定不会比 $dis(i,u)+dis(u,v)+dis(v,j)$ 更优，所以加边的更新时正确的。

代码如下：
```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const int N = 505;
int n, m, t, d[N], cnt;
ll dis[N][N], inf, ans;
int main(){
	scanf("%d%d", &n, &m);
	memset(dis, 127, sizeof(dis));
	inf = dis[0][0];
	for(int i=1; i<=n+1; ++i){
		dis[i][i] = 0;
	}
	for(int i=1,u,v,w; i<=m; ++i){
		scanf("%d%d%d", &u, &v, &w);
		dis[u][v] = min(dis[u][v],(ll)w);
		dis[v][u] = min(dis[v][u],(ll)w);
	}
	scanf("%d%d", &cnt, &t);
	++n;//(n+1)作为机场的中转点
	for(int i=1,x; i<=cnt; ++i){
		scanf("%d", &x);
		dis[n][x] = min(dis[n][x],0ll);
		dis[x][n] = min(dis[x][n],(ll)t);
	}

	for(int k=1; k<=n; ++k)
		for(int i=1; i<=n; ++i)
			for(int j=1; j<=n; ++j){
				if(dis[i][k]!=inf && dis[k][j]!=inf)
					dis[i][j] = min(dis[i][j],dis[i][k]+dis[k][j]);
			}

	int q; scanf("%d", &q);
	while(q--){
		int opt, x, y, w;
		scanf("%d", &opt);
		if(opt == 1){
			scanf("%d%d%d", &x, &y, &w);
			dis[x][y] = min(dis[x][y],1ll*w);
			dis[y][x] = min(dis[y][x],1ll*w);
			for(int i=1; i<=n; ++i)
				for(int j=1; j<=n; ++j){
					if(dis[i][x]!=inf && dis[y][j]!=inf)
						dis[i][j] = min(dis[i][j],dis[i][x]+dis[x][y]+dis[y][j]);
					if(dis[i][y]!=inf && dis[x][j]!=inf)
						dis[i][j] = min(dis[i][j],dis[i][y]+dis[y][x]+dis[x][j]);
				}
		}else if(opt == 2){
			scanf("%d", &x);
			dis[x][n] = min(dis[x][n],1ll*t);
			dis[n][x] = min(dis[n][x],0ll);
			for(int i=1; i<=n; ++i)
				for(int j=1; j<=n; ++j){
					if(dis[i][x]!=inf && dis[n][j]!=inf)
						dis[i][j] = min(dis[i][j],dis[i][x]+dis[x][n]+dis[n][j]);
					if(dis[i][n]!=inf && dis[x][j]!=inf)
						dis[i][j] = min(dis[i][j],dis[i][n]+dis[n][x]+dis[x][j]);
				}
		}else{
			ans = 0;
			for(int i=1; i<n; ++i)//记住n是加上了1的（机场中转点）
				for(int j=1; j<n; ++j)
					if(dis[i][j] != inf) ans += dis[i][j];
			printf("%lld\n", ans);
		}
		/*for(int i=1; i<=n; ++i){
			for(int j=1; j<=n; ++j)
				printf("%lld ", dis[i][j]);
			putchar('\n');
		}*/
	}
	return 0;
}
```

---

### 题解 26：题解：AT_abc416_e [ABC416E] Development

- 作者：lty2233（UID 1013479）
- 发布时间：2025-07-27 13:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qpg1yl9y

本题目考虑使用弗洛伊德算法实现。由于修改只有单点，注意我们可以将改边看为改两个点，我们便可以在平方的复杂度下实现修改，即只对修改过的点进行计算操作。

或者是用 dp 的思想进行描述。对于弗洛伊德中的 $f_{i,j,k}$ 这一数组，表示从点 $i$ 到点 $j$，途中经过 $k$ 的最短距离，经过状态压缩就到了 $f_{i,j}$，而若进行单点 $k$ 修改，所有经过 $k$ 点的都要进行修改，因为最后一维变了，即两个循环，遍历所有点即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=500;
const int M=1000;
int n,m;
int u,v;
ll w;
ll f[N+5][N+5];
int k;
ll T;
int d[N+M+5];
int q;
int opt,x,y;
ll t;

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	memset(a,0x3f,sizeof(a));
	for(int i=1;i<=n;i++)
		f[i][i]=0;
	for(int i=1;i<=m;i++){
		cin>>u>>v>>w;
		f[u][v]=f[v][u]=min(f[v][u],w);
	}
	cin>>k>>T;
	for(int i=1;i<=k;i++)
		cin>>d[i];
	for(int i=1;i<=k;i++)
		for(int j=1;j<=k;j++)
			if(i!=j)
				f[d[i]][d[j]]=f[d[j]][d[i]]=min(f[d[j]][d[i]],T);
	for(int k=1;k<=n;k++)
		for(int i=1;i<=n;i++)
			for(int j=1;j<=n;j++)
				f[i][j]=min(f[i][j],f[i][k]+f[k][j]);
	cin>>q;
	while(q--){
		cin>>opt;
		if(opt==1){
			cin>>x>>y>>t;
			f[x][y]=f[y][x]=min(f[y][x],t);
			for(int u=1;u<=n;u++)
				for(int v=1;v<=n;v++)
					f[u][v]=f[v][u]=min({f[u][v],f[u][x]+f[x][v],f[u][y]+f[y][v]});
		}
		else if(opt==2){
			cin>>x;
			d[++k]=x;
			for(int i=1;i<k;i++)
				f[d[i]][d[k]]=f[d[k]][d[i]]=min(f[d[k]][d[i]],T);
			for(int i=1;i<=n;i++)
				for(int j=1;j<=n;j++)
					f[i][x]=f[x][i]=min(f[i][x],f[i][j]+f[j][x]);
			for(int u=1;u<=n;u++)
				for(int v=1;v<=n;v++)
					f[u][v]=f[v][u]=min(f[u][v],f[u][x]+f[x][v]);
		}
		else{
			ll ans=0;
			for(int u=1;u<=n;u++)
				for(int v=1;v<=n;v++)
					ans+=(f[u][v]==0x3f3f3f3f3f3f3f3f)?(0):(f[u][v]);
			cout<<ans<<"\n";
		}
	}
	return 0;
}
```

---

### 题解 27：题解：AT_abc416_e [ABC416E] Development

- 作者：DerRichter（UID 768951）
- 发布时间：2025-07-27 17:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ydauqp0w

## 题意
给定一张 $n$ 个点 $m$ 条边的无向带权连通图，有 $k$ 个机场，分别是 $D_1, D_2, \dots, D_k$，这些机场之间可以通过 $t$ 时间互相到达。现有 $q$ 次操作，每次操作分为三种：
- `1 u v w` 在 $u, v$ 间连一条长度为 $w$ 的无向边；
- `2 u` 在 $u$ 点建设一个机场；
- `3` 查询 $\sum \limits_{i = 1}^n \sum \limits_{j = 1}^n dis(i, j)$，其中 $dis(u, v)$ 表示 $u$ 点和 $v$ 点之间的距离。

$\color {red} 1 \le n \le 500, 1 \le q \le 1000$。

## 思路
前置芝士：Floyd。

建议前置题目：[P6464 [传智杯 #2 决赛] 传送门](https://www.luogu.com.cn/problem/P6464)。

由于 $n$ 极小，所以我们可以考虑使用时间 $n^3$ 的 Floyd。其优点是可以处理出任意两点间的距离，缺点显而易见，但对付此题的操作 3 已经够用了。

如果你做过上面所说的前置题，那么操作 1 你一定是会做的：只需维护经过 $u, v$ 两点的最短路即可。但是现在问题出在操作 2。

可以尝试在机场之间暴力建边，但是在操作 2 时，需要对每个机场节点（？vjugde 广告误入）都进行更新最短路操作。所以我们需要考虑将所有的机场看做一个点，这样操作更加快捷。

因为所有机场之间的距离都是 $t$，所以我们可以建立一个**中继点**，并将所有的机场节点连向这个中继点。但是问题又来了，边权为多少呢？若边权为 $t$，那么通过两个机场的时间成了 $2t$，明显错误。若我们将边权是视为 0，然后特判中继点，这样理论上可以实现，但是比较麻烦。我们需要一种更加方便好写的方式。

注意到，可以从每个机场节点向中继点连一条**边权为 0** 的单向边，再从中继点向每个机场节点连一条**边权为 $t$** 的单向边，这样每个点从中继点经过的代价就正好是 $t$，而经过机场节点不换机场的代价为 0。

将这个中继点按照正常的点计算最短路，然后在操作 2 时将给定的点按照上述方式向中继点连边，然后正常计算答案即可。

## 代码
```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int MAXN = 5e2 + 10;
const ll INF = 1e18;

struct Edge {
  int u, v, w;
};

int n, m, r, t, q;
ll d[MAXN][MAXN];
bool vis[MAXN];
vector<Edge> E;

void Work() {
  int op;
  cin >> op;
  if (op == 1) {
    int u, v, w;
    cin >> u >> v >> w;
    for (int i = 1; i <= n + 1; i++) {
      for (int j = 1; j <= n + 1; j++) {
        d[i][j] = min(d[i][j], d[i][u] + w + d[v][j]);
        d[i][j] = min(d[i][j], d[i][v] + w + d[u][j]);
      }
    }
    d[u][v] = min(d[u][v], 1ll * w);
    d[v][u] = min(d[v][u], 1ll * w);
  } else if (op == 2) {
    int u;
    cin >> u;
    d[u][n + 1] = t;
    d[n + 1][u] = 0;
    for (int i = 1; i <= n + 1; i++) {
      for (int j = 1; j <= n + 1; j++) {
        d[i][j] = min(d[i][j], d[i][u] + d[u][n + 1] + d[n + 1][j]);
        d[i][j] = min(d[i][j], d[i][n + 1] + d[n + 1][u] + d[u][j]);
      }
    }
  } else {
    ll ans = 0;
    for (int i = 1; i <= n; i++) {
      for (int j = 1; j <= n; j++) {
        ans += d[i][j] == INF ? 0 : d[i][j];
      }
    }
    cout << ans << '\n';
  }
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> m;
  for (int i = 1; i <= n + 1; i++) {
    for (int j = 1; j <= n + 1; j++) {
      d[i][j] = i == j ? 0 : INF;
    }
  }
  for (ll i = 1, u, v, w; i <= m; i++) {
    cin >> u >> v >> w;
    d[u][v] = min(d[u][v], w);
    d[v][u] = min(d[v][u], w);
  }
  cin >> r >> t;
  for (int i = 1, x; i <= r; i++) {
    cin >> x;
    d[x][n + 1] = t;
    d[n + 1][x] = 0;
  }
  for (int k = 1; k <= n + 1; k++) {
    for (int i = 1; i <= n + 1; i++) {
      for (int j = 1; j <= n + 1; j++) {
        ll w = d[i][k] + d[k][j];
        d[i][j] = min(d[i][j], w);
      }
    }
  }
  for (cin >> q; q--; Work());
  return 0;
}
```

---

### 题解 28：题解：AT_abc416_e [ABC416E] Development

- 作者：Muyangmiku（UID 933074）
- 发布时间：2025-07-27 11:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e1p3xwma

十年 OI 一场空，不开 long long 见祖宗。
## 题目大意
给你一个 $N$ 个点，$M$ 条边的无向图，图中有 $K$ 个点有机场，有机场的点可以耗时 $T$ 时抵达另一个有机场的点。

有 $Q$ 个查询，分为 $3$ 种:加边、加机场、询问所有联通的点之间的最短距离之和。
## 分析
注意到 $N\leq500$，还要求最短路、加边，我们可以直接使用邻接矩阵存图，并用 Floyd 计算多源最短路。

使用 Floyd 进行加边操作很简单，假设加上了连接 $u,v$ 长度为 $w$ 的边，状态转移方程如下：

$$dis_{i,j}=min\{dis_{i,j},dis_{i,u}+w+dis_{v,j},dis_{i,v}+w+dis_{u,j}\}$$

但是添加机场应该怎么处理呢？其实很简单（~~虽然我在比赛的时候 D 没开 long long 调了好久导致E没时间~~）。

可以**添加一个虚点** $N+1$，让这个点与所有有机场的点连接一条长为 $\frac{T}{2}$ 的边。有点新建机场时，只需让它与 $N+1$ 连边，即转化为加边操作，如上述方程转移即可。

为了避免浮点数一开始先将边权乘以 $2$，最后计算时再除以 $2$。
## 代码
（上一题没开 long long 有阴影了）
```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
const int N=505;
int n,m,g[N][N],k,t;
void add(int u,int v,int w){
	for(int i=1;i<=n+1;i++)
		for(int j=1;j<=n+1;j++)
			g[i][j]=min({g[i][j],g[i][u]+w+g[v][j],g[i][v]+w+g[u][j]}); 
} 
signed main(){
	memset(g,0x3f,sizeof(g));
	int inf=g[0][0];
	cin>>n>>m;
	for(int i=1;i<=n+1;i++) g[i][i]=0;
	while(m--){
		int u,v,w;
		scanf("%lld%lld%lld",&u,&v,&w);
		g[u][v]=g[v][u]=min(g[u][v],w*2);
	} 
	cin>>k>>t;
	int d;
	for(int i=1;i<=k;i++) scanf("%lld",&d),g[d][n+1]=g[n+1][d]=t; //机场n+1 
	for(int k=1;k<=n+1;k++)//floyd
		for(int i=1;i<=n+1;i++)
			for(int j=1;j<=n+1;j++)
				g[i][j]=min(g[i][j],g[i][k]+g[k][j]);
	int q,op;
	cin>>q;
	while(q--){
		scanf("%lld",&op);
		if(op==1){
			int u,v,w;
			scanf("%lld%lld%lld",&u,&v,&w);
			add(u,v,2*w);
		}
		else if(op==2){
			int x;
			scanf("%lld",&x);
			add(x,n+1,t);
		}
		else{
			int tot=0;
			for(int i=1;i<=n;i++)
				for(int j=1;j<=n;j++)
					if(g[i][j]!=inf) tot+=g[i][j]/2;
			printf("%lld\n",tot);
		}
	} 
	return 0;
} 
```

---

### 题解 29：题解：AT_abc416_e [ABC416E] Development

- 作者：残阳如血（UID 726139）
- 发布时间：2025-07-28 15:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gafj7mla

注意到机场之间互相连通（类似强连通分量），那么就可以将整个机场系统当成一个点来维护。同时要求全源最短路，那么可以使用 Floyd。

维护一个道路的邻接矩阵，这样子加入道路就可以 $O(n^2)$ 更新。

:::info[矩阵更新做法]{open}

考虑新加入的边 $u\to v$，由于其他边原本就存在，那么点对可以试着用新边更新。

假设枚举到了点对 $x\leadsto y$，那么除了原本存在的路径，还可能多了如下两条路径：
- $x \leadsto u \to v\leadsto y$。
- $x \leadsto v \to u \leadsto y$。

试着用这两条路径长度更新原长即可。

:::

然后对于机场，再开一个数组 $h_u$ 表示 $u$ 只用道路到机场系统的最短距离。这个也是很好额外维护的，初始化的时候遍历所有机场，然后用 Floyd 跑出来的最短路取 $\min$ 更新。

最后两点之间的最短距离要么是道路上的最短距离（实时用 Floyd 维护了），或者是 $h_u+T+h_v$（即从起点 $u$ 先到机场，搭乘飞机后，从离 $v$ 最近的机场前往 $v$）。

[record](https://atcoder.jp/contests/abc416/submissions/67954206)。

---

### 题解 30：题解：AT_abc416_e [ABC416E] Development

- 作者：ManCityFC（UID 672044）
- 发布时间：2025-07-28 16:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kyylqy93

前排提示：这道题有重边。

### 思路

从城市 $a$ 到 $b$ 的距离在不考虑走机场的情况下就是 $dis_{a,b}$ 在这之中如果有机场的话就是 $dis_{a,x}+T+dis_{y,b}$。这里的 $x$ 和 $y$ 均指的是距离 $a$ 和 $b$ 最小的机场。在这后面，我会用 $dis\_ap$ 数组记录。

那么答案就是两者取最小值。

$dis$ 数组就直接用 floyd 维护即可。

接着分别考虑这几种操作。

#### 操作一

加边时，直接计算 $x$ 所连接的点到 $y$ 所连接的点取 $\min$ 就行。

复杂度 $O(n^2)$。

#### 操作二

增加机场 $x$，直接让 $airport_x=1$ 就行。

我只在最后询问时计算最近机场。

#### 操作三

查询这一部分我们首先计算距离最近机场，复杂度是 $O(n^2)$。

接着是计算总和，对于 $i$ 和 $j$，答案就是 $$\min(dis_{i,j},dis\_ap_i+T+dis\_ap_j)$$。

### 代码
```cpp
signed main()
{
	fastread;
	cin>>n>>m;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			dis[i][j]=INF;
	for(int i=1;i<=n;i++) dis[i][i]=0;
	for(int i=1,u,v,w;i<=m;i++)
	{
		cin>>u>>v>>w;
		dis[u][v]=dis[v][u]=min(dis[v][u],w);
	}
	cin>>k>>air_t;
	for(int i=0,x;i<k;i++)
	{
		cin>>x;
		ap[x]=1;
	}
	for(int to=1;to<=n;to++)
	{
		for(int i=1;i<=n;i++)
		{
			if(dis[i][to]==INF) continue;
			for(int j=1;j<=n;j++)
			{
				int w=dis[i][to]+dis[to][j];
				if(w<dis[i][j]) dis[i][j]=w;
			}
		}
	}
	cin>>q;
	int op,x,y,t;
	while(q--)
	{
		
		cin>>op;
		if(op==1)
		{
			cin>>x>>y>>t;
			for(int i=1;i<=n;i++)
			{
				if(dis[i][x]==INF&&dis[i][y]==INF) continue;
				for(int j=1;j<=n;j++)
				{
					int v=dis[i][x]+t+dis[y][j];
					if(v<dis[i][j]) dis[i][j]=v;
					v=dis[i][y]+t+dis[x][j];
					if(v<dis[i][j]) dis[i][j]=v;
				}
			}
		}
		else if(op==2)
		{
			cin>>x;
			ap[x]=1;
		}
		else
		{
			for(int i=1;i<=n;i++)
				dis_ap[i]=INF;
			for(int to=1;to<=n;to++)
			{
				if(!ap[to]) continue;
				for(int i=1;i<=n;i++)
					if(dis[i][to]<dis_ap[i])
                      dis_ap[i]=dis[i][to];
			}
			int sum=0;
			for(int i=1;i<=n;i++)
			{
				for(int j=1;j<=n;j++)
				{
					int v=dis[i][j];
					if(dis_ap[i]<INF&&dis_ap[j]<INF)
					{
						int w=dis_ap[i]+air_t+dis_ap[j];
						v=min(v,w);
					}
					if(v<INF) sum+=v;
				}
			}
			cout<<sum<<endl;
		}
	}
	return 0;
}
```

---

### 题解 31：题解：AT_abc416_e [ABC416E] Development

- 作者：zhoujiefu（UID 378915）
- 发布时间：2025-07-27 20:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f7hrvm0j

考虑到 $O(qn^2)$ 在 AT 神机下可以过，我们考虑使用 $O(n^3)$ 的 floyd。我们先预处理出任意两个点之间的最短路 $dis_{i,j}$，并预处理出一个点到离它最近的有机场的点的距离 $d_i$。接下来处理每次操作。对于加边的操作，只有这经过这两个点才有可能去松弛别人。所以我们直接 $O(n^2)$ 地暴力枚举，看是否能松弛。对于添加机场地操作，我们只需要去更新其它点到机场的最小距离即可。对于每次查询操作，暴力枚举每两个点，则这两个点不是通过道路到，就是坐飞机。所以 $f(x,y)=min(dis_{i,j},d_i+t+d_j)$。实现时要关注好两个点是否可达。具体实现参考代码。
```cpp
#include<bits/stdc++.h>
#define int long long
#define rep(i,a,b) for(int i=a;i<=b;i++)
using namespace std;
const int N=505;
int n,m,k,t;
int dis[N][N],d1[N];
bool hasa[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	memset(dis,0x3f,sizeof(dis));
	rep(i,1,n) dis[i][i]=0;
	rep(i,1,m){
		int u,v,w;
		cin>>u>>v>>w;
		dis[u][v]=min(dis[u][v],w);
		dis[v][u]=dis[u][v];
	}
	rep(k,1,n){
		rep(i,1,n){
			rep(j,1,n){
				dis[i][j]=min(dis[i][j],dis[i][k]+dis[k][j]);
			}
		}
	}
	cin>>k>>t;
	rep(i,1,k){
		int d;cin>>d;
		hasa[d]=1;
	}
	memset(d1,0x3f,sizeof(d1));
	rep(i,1,n){
		if(hasa[i]) d1[i]=0;
		else{
			rep(j,1,n){
				if(hasa[j]&&dis[i][j]<d1[i]){
					d1[i]=dis[i][j];
				}
			}
		}
	}
	int q;cin>>q;
	while(q--){
		int op;cin>>op;
		if(op==1){
			int x,y,t;
			cin>>x>>y>>t;
			rep(i,1,n){
				rep(j,1,n){
					dis[i][j]=min(dis[i][j],dis[i][x]+t+dis[y][j]);
					dis[i][j]=min(dis[i][j],dis[i][y]+t+dis[x][j]);
				}
			}
			int d1x=d1[x],d1y=d1[y];
			d1[x]=min(d1[x],d1y+t);
			d1[y]=min(d1[y],d1x+t);
			rep(i,1,n){
				d1[i]=min(d1[i],dis[i][x]+d1[x]);
				d1[i]=min(d1[i],dis[i][y]+d1[y]);
			}
		}else if(op==2){
			int x;cin>>x;
			if(hasa[x]) continue;
			hasa[x]=1;
			rep(i,1,n) d1[i]=min(d1[i],dis[i][x]);
		}else{
			int ans=0;
			rep(i,1,n){
				rep(j,1,n){
					int now=min(dis[i][j],d1[i]+t+d1[j]);
					if(now<0x3f3f3f3f3f3f3f3f) ans+=now;
				}
			}
			cout<<ans<<'\n';
		}
	}
	return 0;
}

```

---

### 题解 32：题解：AT_abc416_e [ABC416E] Development

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-07-27 19:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6nzizj5y

E 还没有题解？看来 E 大于 F，哈哈。

## 思路

我们设 $dist_{i,j}$ 为 $i$ 城市到 $j$ 城市不做飞机的最短距离，$dis_{i}$ 为城市 $i$ 到最近机场的距离，那么 $x$ 到 $y$ 的最短距离就是 $\min(dist_{x,y},dis_x+t+dis_y)$。

考虑加边，其实很简单，就是以 $x,y$ 为中继点更新一下即可，时间 $O(n^2)$。

加机场更简单，直接更新即可，单次 $O(m)$。

查询

所以总时间 $O(q(n^2+n^2+m))$，十分好码。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5005;
const int INF=4e18;
int dist[N][N];
int adis[N];
vector<int>air;
signed main()
{
	int n,m;
	scanf("%lld%lld",&n,&m);
	for(int i=0;i<n;i++)
		for(int j=0;j<n;j++)
			dist[i][j]=(i==j)?0:INF;
	for(int i=0;i<m;i++)
	{
		int a,b,c;
		scanf("%lld%lld%lld",&a,&b,&c);
		a--;b--;
		if(c<dist[a][b]) dist[a][b]=dist[b][a]=c;
	}
	int k,t;
	scanf("%lld%lld",&k,&t);
	for(int i=0;i<k;i++)
	{
		int d;
		scanf("%lld",&d);
		air.push_back(d-1);
	}
	for(int k=0;k<n;k++)
		for(int i=0;i<n;i++)
			if(dist[i][k]!=INF)
				for(int j=0;j<n;j++)
					if(dist[i][k]+dist[k][j]<dist[i][j])
						dist[i][j]=dist[i][k]+dist[k][j];
	for(int i=0;i<n;i++)
	{
		adis[i]=INF;
		for(int a:air)
			if(dist[i][a]<adis[i])
				adis[i]=dist[i][a];
	}
	int q;
	scanf("%lld",&q);
	while(q--)
	{
		int type;
		scanf("%lld",&type);
		if(type==1)
		{
			int x,y,t;
			scanf("%lld%lld%lld",&x,&y,&t);
			x--;y--;
			if(t<dist[x][y])
			{
				dist[x][y]=dist[y][x]=t;
				for(int i=0;i<n;i++)
				{
					if(dist[i][x]==INF&&dist[i][y]==INF) continue;
					for(int j=0;j<n;j++)
					{
						int c1=dist[i][x]+t+dist[y][j];
						if(c1<dist[i][j]) dist[i][j]=c1;
						int c2=dist[i][y]+t+dist[x][j];
						if(c2<dist[i][j]) dist[i][j]=c2;
					}
				}
				if(!air.empty())
				{
					for(int i=0;i<n;i++)
					{
						adis[i]=INF;
						for(int a:air)
							if(dist[i][a]<adis[i])
								adis[i]=dist[i][a];
					}
				}
			}
		}
		else if(type==2)
		{
			int x;
			scanf("%lld",&x);
			x--;
			air.push_back(x);
			for(int i=0;i<n;i++)
				if(dist[i][x]<adis[i])
					adis[i]=dist[i][x];
		}
		else
		{
			int ans=0;
			for(int i=0;i<n;i++)
			{
				for(int j=0;j<n;j++)
				{
					int res=dist[i][j];
					if(adis[i]!=INF&&adis[j]!=INF)
					{
						int v=adis[i]+t+adis[j];
						if(v<res) res=v;
					}
					if(res!=INF) ans+=res;
				}
			}
			printf("%lld\n",ans);
		}
	}
	return 0;
}
```

---

### 题解 33：题解：AT_abc416_e [ABC416E] Development

- 作者：biyi_mouse（UID 574849）
- 发布时间：2025-07-27 13:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e5uvjxw4

和官解不一样，感觉没啥技术，就是代码挺长。

显然 $\Theta(QN^2)$ 能过，所以考虑 floyd。

加一条边 $(a, b, c)$，就 `f[i][j] = min(f[i][j], f[i][a] + c + f[b][j])` 更新一下即可（注意这里是双向边，另一种情况也要更新）。

如果一个点变成了机场，那相当于直接连了 $K$ 条边，直接更新会超时。

但你注意到这里所有边都类似于 `f[i][u] + c + f[x][j]`，其中 `f[x][j]` 是固定的，所以只要预处理一下 `f[i][u]` 的最小值来更新即可。

```cpp
const int N = 510;
int n, m, k, T, q, d[N];
int g[N][N], minv[N], minv2[N];

signed main() {
    n = read(), m = read();
    for (int i = 0; i <= n; i ++)
        for (int j = 0; j <= n; j ++) g[i][j] = 1e18;
    while (m --) {
        int a = read(), b = read(), c = read();
        g[a][b] = min(g[a][b], c);
        g[b][a] = min(g[b][a], c);
    }
    k = read(), T = read();
    for (int i = 1; i <= k; i ++) d[i] = read();
    for (int i = 1; i <= k; i ++)
        for (int j = i + 1; j <= k; j ++)
            g[d[i]][d[j]] = min(g[d[i]][d[j]], T), g[d[j]][d[i]] = min(g[d[j]][d[i]], T); 
    for (int i = 1; i <= n; i ++) g[i][i] = 0;
    for (int k = 1; k <= n; k ++)
        for (int i = 1; i <= n; i ++)
            for (int j = 1; j <= n; j ++)
                g[i][j] = min(g[i][j], g[i][k] + g[k][j]);
    for (int i = 1; i <= n; i ++) {
        minv[i] = minv2[i] = 1e18;
        for (int j = 1; j <= k; j ++) minv[i] = min(minv[i], g[i][d[j]]), minv2[i] = min(minv2[i], g[d[j]][i]);
    }
    int q = read();
    while (q --) {
        int op = read();
        if (op == 1) {
            int a = read(), b = read(), c = read();
            g[a][b] = min(g[a][b], c); g[b][a] = min(g[b][a], c);
            for (int i = 1; i <= n; i ++)
                for (int j = 1; j <= n; j ++) {
                    g[i][j] = min(g[i][j], g[i][a] + c + g[b][j]);
                    g[i][j] = min(g[i][j], g[i][b] + c + g[a][j]);
                }
            for (int i = 1; i <= n; i ++) {
                minv[i] = minv2[i] = 1e18;
                for (int j = 1; j <= k; j ++) minv[i] = min(minv[i], g[i][d[j]]), minv2[i] = min(minv2[i], g[d[j]][i]);
            }
        } else if (op == 2) {
            int x = read();
            for (int i = 1; i <= k; i ++) {
                g[d[i]][x] = min(g[d[i]][x], T), g[x][d[i]] = min(g[x][d[i]], T);
                minv[d[i]] = min(minv[d[i]], T), minv[x] = min(minv[x], T);
            }
            d[++ k] = x;
            for (int i = 1; i <= n; i ++)
                for (int j = 1; j <= n; j ++) {
                    g[i][j] = min(g[i][j], minv[i] + T + g[x][j]);
                    g[i][j] = min(g[i][j], g[i][x] + T + minv2[j]);
                }
            for (int i = 1; i <= n; i ++) {
                minv[i] = minv2[i] = 1e18;
                for (int j = 1; j <= k; j ++) minv[i] = min(minv[i], g[i][d[j]]), minv2[i] = min(minv2[i], g[d[j]][i]);
            }
        } else {
            int ans = 0;
            for (int i = 1; i <= n; i ++)
                for (int j = 1; j <= n; j ++)
                    ans += g[i][j] > 1e17 ? 0 : g[i][j];
            printf("%lld\n", ans);
        }
    }
    return 0;
}
```

---

### 题解 34：题解：AT_abc416_e [ABC416E] Development

- 作者：pipilong2024（UID 1258210）
- 发布时间：2025-07-27 11:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h49nbnvt

### 前言
谁懂一个只会一点图论的人在 ABC 最后三十分钟看到 E 是图论的救赎感。

### 题目翻译
AtCoder 国家有 $N$ 座城市，编号从 $1$ 到 $N$ ，还有 $M$ 条公路和 $K$ 个机场。

$i$ /-th公路双向连接 $A_i$ 和 $B_i$ 两个城市，全程需要 $C_i$ 个小时。 $D_1,\ldots,D_K$ 个城市有机场，您可以在 $T$ 个小时内往返于有机场的城市之间。

按顺序处理 $Q$ 个查询。每个查询都是以下三种类型之一：

- `1 x y t`：在 $t$ 小时内建造一条双向连接 $x$ 和 $y$ 两个城市的道路。
- `2 x`:在城市 $x$ 建造机场。
- `3`:设 $f(x,y)$ 为从城市 $x$ 出发，使用公路和机场到达城市 $y$ 所需的最小小时数，若无法到达，则为 $0$ 。求 $\sum_{x=1}^{N}\sum_{y=1}^{N}f(x,y)$ 。

### 题目分析
$N \le 500$，显然本题 floyd，在加上操作三，求全源最短路没错了。 

没有头绪，考虑使用干瞪法瞪出正解复杂度，时限为 $3.5$ 秒，$N$ 和 $Q$ 都不大，容易猜出正解复杂度为 $O(QN^2)$，多一个 $\log N$ 也是有可能的，不过没必要。

如果你经常做最短路的题，对于机场的处理方法应该会很熟悉，**建造一个虚拟节点 $N+1$**，题面中的边都是双向边，为了满足 $f(x,y)=f(y,x)(1 \le x,y \le N+1)$，虚拟节点与普通节点的边我们也建双向边，同时为了避免小数 $\frac{T}{2}$ 的出现，我们将所有边的长度乘二，最后输出答案时再除以二。  
这样我们就将操作一二归为一类了，可是更新完边后，又该如何在 $O(N^2)$ 的效率内完成 $f$ 数组的更新呢？设想如果 $f(i,j)$ 由 $f(i,k)+f(k,j)$ 转移来，且满足 $i \ne x，j \ne y$，那么更新 $f(x,y)$ 显然不影响 $f(i,j)$ 答案，**换句话说，如果 $f(i,j)$ 会被 $f(x,y)$ 影响，当且仅当 $f(i,j)$ 的路径会经过 $(x,y)$ 这一条边**。

操作三就更为简单了，只需暴力枚举 $x,y$ 求和即可，不过要记得将答案除以二。

### code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define inf 0x3f3f3f3f3f3f3f3f
const int maxn = 510;
int n, m, k, T, q;
int f[maxn][maxn];
bool is[maxn];//is表示该点是否有建设机场，其实可以删去（笔者是把赛时代码直接搬过来的 
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	memset(f, 0x3f, sizeof f);//初始化 
	cin >> n >> m;
	for (int i = 1; i <= n + 1; i++) f[i][i] = 0;//自环 
	for (int i = 1, u, v, w; i <= m; i++) {
		cin >> u >> v >> w;
		f[u][v] = f[v][u] = min(f[u][v], 2 * w);//注意边权建二倍 
	}
	cin >> k >> T;
	for (int i = 1, d; i <= k; i++) {
		cin >> d;
		is[d] = 1;
		f[d][n + 1] = min(f[d][n + 1], T);
		f[n + 1][d] = min(f[n + 1][d], T);//单向是T，从x -> n+1 -> y就是2T，也满足了二倍关系 
	}
	for (int k = 1; k <= n + 1; k++) {
		for (int i = 1; i <= n + 1; i++) {
			for (int j = 1; j <= n + 1; j++) {
				if (f[i][k] >= inf || f[k][j] >= inf) continue;
				f[i][j] = min(f[i][j], f[i][k] + f[k][j]);
			}
		}
	}//floyd板子 
	cin >> q;
	while (q--) {
		int opt, x, y, w;
		cin >> opt;
		if (opt == 1) {
			cin >> x >> y >> w;
			if (f[x][y] <= 2 * w) continue;
			f[x][y] = f[y][x] = 2 * w;
			for (int i = 1; i <= n + 1; i++) {
				for (int j = 1; j <= n + 1; j++) {
					if (f[i][x] >= inf || f[x][j] >= inf)  continue;
					f[i][j] = min(f[i][j], f[i][x] + f[x][j]);
				}
			}
			for (int i = 1; i <= n + 1; i++) {
				for (int j = 1; j <= n + 1; j++) {
					if (f[i][y] >= inf || f[y][j] >= inf)  continue;
					f[i][j] = min(f[i][j], f[i][y] + f[y][j]);
				}
			}//枚举起点和重点更新，板子中的k就默认为x,y 
		} else if (opt == 2) {
			cin >> x;
			if (is[x]) continue;
			is[x] = 1;
			if (f[x][n + 1] > T) {
				f[x][n + 1] = T;
				f[n + 1][x] = T;
			}
			int y = n + 1;//为了偷懒，这里定义y，下面的代码可以直接复制42-53行代码 
			for (int i = 1; i <= n + 1; i++) {
				for (int j = 1; j <= n + 1; j++) {
					if (f[i][x] >= inf || f[x][j] >= inf)  continue;
					f[i][j] = min(f[i][j], f[i][x] + f[x][j]);
				}
			}
			for (int i = 1; i <= n + 1; i++) {
				for (int j = 1; j <= n + 1; j++) {
					if (f[i][y] >= inf || f[y][j] >= inf)  continue;
					f[i][j] = min(f[i][j], f[i][y] + f[y][j]);
				}
			}//同样是更新操作 
		} else {
			int res = 0;
			for (int i = 1; i <= n; i++) {
				for (int j = 1; j <= n; j++) {
					if (f[i][j] >= inf) continue;//如果不可达就直接continue，相当于没加，也就是0 
					res += f[i][j] / 2;//注意除以二 
				}
			}
			cout << res << "\n";//输出 
		}
	}
	return 0;
}
```

---

### 题解 35：题解：AT_abc416_e [ABC416E] Development

- 作者：XCDRF（UID 685825）
- 发布时间：2025-07-27 10:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xjczsyn6

# AT\_abc416\_e \[ABC416E] Development 题解

[题目链接](https://atcoder.jp/contests/abc416/tasks/abc416_e)

[转至专栏阅读](https://www.luogu.com.cn/article/xjczsyn6)

## 解题思路

题目的核心是让我们计算所有点之间的最短路径。观察数据范围可以发现，这个题可以用 Floyd 算法解决。

先简化一下问题，考虑没有机场时的做法。

开始时可以先跑一遍 Floyd 算出每个点之间的最短路。

当添加了一条连接 $x,y$，边权为 $t$ 的边时。$i$ 和 $j$ 之间的最短距离会变成以下情况之一：

- 从 $i$ 到 $x$，经过新边，再从 $y$ 到 $j$。
- 从 $i$ 到 $y$，经过新边，再从 $x$ 到 $j$。
- 保持不变。

每次枚举 $i,j$ 的时间复杂度是 $O(n^2)$ 的。这样就可以在 $O(n^3+qn^2)$ 的时间复杂度下解决这个问题。

再来考虑有机场时的做法。

如果暴力建边，把增加一个机场视作向之前的所有机场连一条边权为 $t$ 的边的话。每次增加机场的时间复杂度是 $O(n^3)$，我们无法接受。

这时可以想到建立一个虚点，将每个机场向一个虚点连边权为 $t$ 的边（反向边边权为 $0$）。这样的话新增一个机场只需要添加一条连接该机场和虚点的边，具体实现过程就跟上文所说的一样了。时间复杂度 $O(n^3+qn^2)$。

## 参考代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=505,inf=1e18;
int n,m,k,t,q,tot,op,x,y,z;
int f[N][N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>m;
	n++;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++) f[i][j]=(i==j?0:inf);
	for(int i=1;i<=m;i++){
		cin>>x>>y>>z;
		f[x][y]=min(f[x][y],z);
		f[y][x]=min(f[y][x],z);
	} 
	cin>>k>>t;
	for(int i=1,x;i<=k;i++){
		cin>>x;
		f[x][n]=t;
		f[n][x]=0;
	}
	for(int k=1;k<=n;k++)
		for(int i=1;i<=n;i++)
			for(int j=1;j<=n;j++) f[i][j]=min(f[i][j],f[i][k]+f[k][j]);
	cin>>q;
	while(q--){
		cin>>op;
		if(op==1){
			cin>>x>>y>>z;
			if(z>f[x][y]) continue;
			f[x][y]=z;
			f[y][x]=z;
			for(int i=1;i<=n;i++)
				for(int j=1;j<=n;j++) f[i][j]=min({f[i][j],f[i][x]+z+f[y][j],f[i][y]+z+f[x][j]});
		}
		else if(op==2){
			cin>>x;
			y=n,z=t;
			f[x][y]=z;
			f[y][x]=0;
			for(int i=1;i<=n;i++)
				for(int j=1;j<=n;j++) f[i][j]=min({f[i][j],f[i][x]+z+f[y][j],f[i][y]+0+f[x][j]});
		}
		else{
			int ans=0;
			for(int i=1;i<n;i++)
				for(int j=1;j<n;j++) ans+=(f[i][j]==inf?0:f[i][j]);
			cout<<ans<<'\n';
		}
	}
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc416/submissions/67988252)

---

### 题解 36：题解：AT_abc416_e [ABC416E] Development

- 作者：Jadonyzx（UID 1164775）
- 发布时间：2025-07-27 07:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2ufcee9d

神秘 e 题，神秘图论建模。

考虑图论建模。建立一个机场点 $CCF$。能到机场的点向 $CCF$ 连一条边权为 $T$ 的边，再由 $CCF$ 到该点连一条边权为 0 的边。最短路即可。

注意到边数达到 $O(n^2)$，我们使用弗洛伊德算法。

但是如果每次都重新算一遍复杂度就来到了 $O(n^4)$。

注意到每次只会更新两个点，因此每次我们在原有最短路的基础上只使用这两个点更新最短路即可。

时间复杂度 $O(n^3)$。

```cpp
#include<bits/stdc++.h>
#define maxn 505
#define int long long
using namespace std;
namespace CZS_Office{
    inline int read(){
        int x=0,f=1;
        char ch=getchar();
        while(ch<'0'||ch>'9'){
            if(ch=='-')f=-1;
            ch=getchar();
        }
        while('0'<=ch&&ch<='9')x=x*10+ch-'0',ch=getchar();
        return x*f;
    }
    inline void write(int x){
        if(x<0){putchar('-');x=-x;}
        if(x>9)write(x/10);putchar(x%10+'0');
        return;
    }
    inline void openfile(){
        freopen(".in","r",stdin);
        freopen(".out","w",stdout);
        return;
    }
    inline void IOS(){
        ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
        return;
    }
    mt19937 rnd(time(0));
    inline void FC(){
        system("fc  .out  .ans");
        return;
    }
}
using namespace CZS_Office;
int n,m,k,q,dis[maxn][maxn],JC,t;
inline void update(int mid){
    for(int l=1;l<=n+1;++l)
        for(int r=1;r<=n+1;++r)
            dis[l][r]=min(dis[l][r],dis[l][mid]+dis[mid][r]);
    return;
}
signed main(){
    n=read();m=read();JC=n+1;
    for(int i=1;i<=n+1;++i){
        for(int j=1;j<=n+1;++j)
            dis[i][j]=1e18;
        dis[i][i]=0;
    }
    for(int i=1;i<=m;++i){
        int u=read(),v=read(),w=read();
        dis[u][v]=min(dis[u][v],w);
        dis[v][u]=min(dis[v][u],w);
    }
    k=read();t=read();
    for(int i=1;i<=k;++i){
        int jc=read();
        dis[jc][JC]=t;
        dis[JC][jc]=0;
    }
    for(int mid=1;mid<=n+1;++mid)
        for(int l=1;l<=n+1;++l)
            for(int r=1;r<=n+1;++r)
                dis[l][r]=min(dis[l][r],dis[l][mid]+dis[mid][r]);
    q=read();
    while(q--){
        int op=read();
        if(op==1){
            int x=read(),y=read(),w=read();
            bool f=0;
            if(dis[x][y]>w){dis[x][y]=w;f=1;}
            if(dis[y][x]>w){dis[y][x]=w;f=1;}
            if(f){update(x);update(y);}
        }
        else if(op==2){
            int x=read();
            dis[x][JC]=t;
            dis[JC][x]=0;
            update(x);update(JC);
        }
        else{
            int ans=0;
            for(int i=1;i<=n;++i)
                for(int j=1;j<=n;++j)
                    if(dis[i][j]<1e18)ans+=dis[i][j];
            write(ans);putchar('\n');
        }
    }
    return 0;
}
```

---

