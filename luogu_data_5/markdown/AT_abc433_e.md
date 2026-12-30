# AT_abc433_e [ABC433E] Max Matrix 2

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc433_e

## 题目描述

给定整数 $N, M$，一个长度为 $N$ 的整数序列 $X = (X_1, X_2, \ldots, X_N)$，以及一个长度为 $M$ 的整数序列 $Y = (Y_1, Y_2, \ldots, Y_M)$。

请你判断是否存在一个 $N$ 行 $M$ 列的整数矩阵 $A = (A_{i,j})$ （$1 \leq i \leq N,\ 1 \leq j \leq M$），满足以下所有条件。如果存在，构造出任意一个满足条件的矩阵 $A$。

- $1 \leq A_{i,j} \leq N \times M$。
- $A_{i,j}$ 的 $N \times M$ 个元素互不相同。
- 对于 $i=1,2,\ldots,N$，有 $\displaystyle \max_{1\leq j\leq M} A_{i,j} = X_i$。
- 对于 $j=1,2,\ldots,M$，有 $\displaystyle \max_{1\leq i\leq N} A_{i,j} = Y_j$。

共有 $T$ 组测试数据；请分别解答每一组数据。

## 输入格式

输入由标准输入给出，格式如下：

$T$

$\text{case}_1$

$\text{case}_2$

$\vdots$

$\text{case}_T$

每组测试数据格式如下：

$N\ M\ X_1\ X_2\ \ldots\ X_N\ Y_1\ Y_2\ \ldots\ Y_M$

## 输出格式

按顺序输出每组测试数据的答案，每组用换行隔开。

对于每组测试，如果不存在符合条件的 $A$，输出 `No`（大小写敏感）。

否则，输出一个符合条件的 $A$，格式如下：

Yes

$A_{1,1}\ A_{1,2}\ \ldots\ A_{1,M}$

$A_{2,1}\ A_{2,2}\ \ldots\ A_{2,M}$

$\vdots$

$A_{N,1}\ A_{N,2}\ \ldots\ A_{N,M}$

如果有多个满足条件的矩阵 $A$，输出任意一个都可。

## 样例

### 样例输入 #1

```text
3
2 3
5 6
5 3 6
3 3
5 4 6
6 2 4
5 4
18 20 19 14 17
18 20 14 15
```

### 样例输出 #1

```text
Yes
5 1 4
2 3 6
No
Yes
18 12 4 9
13 20 1 10
16 19 6 8
2 5 14 3
11 17 7 15
```

## 提示

### 样例解释 1

以第一个测试数据为例。

在样例输出中，所有 $A$ 的元素都在 $1$ 到 $6$ 之间，且均互不相同，并且：

- $\displaystyle \max_{1\leq j\leq 3} A_{1,j} = \max\lbrace 5,1,4\rbrace = 5 = X_1$
- $\displaystyle \max_{1\leq j\leq 3} A_{2,j} = \max\lbrace 2,3,6\rbrace = 6 = X_2$
- $\displaystyle \max_{1\leq i\leq 2} A_{i,1} = \max\lbrace 5,2\rbrace = 5 = Y_1$
- $\displaystyle \max_{1\leq i\leq 2} A_{i,2} = \max\lbrace 1,3\rbrace = 3 = Y_2$
- $\displaystyle \max_{1\leq i\leq 2} A_{i,3} = \max\lbrace 4,6\rbrace = 6 = Y_3$

因此全部条件均被满足。

其他输出，如：

```
Yes
5 3 1
4 2 6
```

同样可以被接受。

### 数据范围

- $1\leq T\leq 10^5$
- $1\leq N, M$
- 所有测试数据中 $\sum N\times M \leq 2\times 10^5$
- $1\leq X_i,Y_j\leq N\times M$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：AT_abc433_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-11-23 16:05
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/t7f2ik4w

赛时看错题这一块。以为可以重复。

哇哦，我们发现直接根据 $X$ 和 $Y$ 两个数组去确定元素位置好像很难诶，换个角度，枚举元素然后根据 $X$ 和 $Y$ 的信息去确定位置吧！

怎么个顺序枚举，从小到大，还是从大到小？明显是从大到小啦，大的数选择余地很少，小的数哪哪都能填啦。

首先你会发现 $n \times m$ 它是有且仅有一个位置可以填的，那就是满足 $X_i = n \times m$ 且 $Y_j = n \times m$ 的 $(i,j)$ 方格。如果没有 $i$ 或者没有 $j$ 或者有多个，都无解！

为之后表述方便，记满足 $X_i = n \times m$ 的 $i$ 为 $Nx$，满足 $Y_j = n \times m$ 的 $j$ 为 $Ny$。

通过这里我们可以发现一个更加一般化的条件，那就是当存在 $X_i = num$ 且 $Y_j = num$ 的时候，不用怀疑，$num$ 别无去处，只能填在 $(i,j)$ 这个格子里。原理简单故不多说。

这只是一条。我们倒序枚举 $num$ 的时候如果满足上面这一条可以直接固定位置——但是，如果只存在一个 $X_i = num$ 或者 $Y_j = num$ 呢？这个时候我们该怎么做？

有一个很厉害的做法，那就是：如果 $X_i = num$，就把 $num$ 填入 $(i,Ny)$ 格子里；如果 $Y_j = num$，就把 $num$  填入 $(Nx,j)$ 格子里。对，总之就是取了 $n \times m$ 所在的行或列，因为在这行列里，只要不重叠，怎么填都不违规。

处理了满足一个的情况，显然也有一个不满足的情况吧。这个时候我们就得从剩余的格子里找“庇护所”了。所谓“庇护所”的话，就是指某个格子能够填的进去 $num$，那么这个格子就是 $num$ 的“庇护所”。一个 $num$ 可能有多个“庇护所”。

现在要做的就是维护这些“庇护所”的集合咯，我这边使用了一个 `vector` 来存储。

这个“庇护所”怎么维护呢？我们发现，当一个 $num$ 填入 $(i,j)$ 这个位置时，它会对 $i$ 这一行和 $j$ 这一列分别进行“庇护”。当一个格子 $(x,y)$ 满足 $x$ 这一行被某个数“庇护”了，并且 $y$ 这一列也被某个数“庇护”了时，这个格子 $(x,y)$ 就成为了一个“庇护所”。

你可能要问了，“庇护”和“庇护所”不都是根据受到“庇护”的那个数的大小而产生的吗，怎么这里只字没提那个数呢？因为你忘了，我们是从大到小枚举 $num$ 的，如果某个格子能够“庇护”一个较大的数，那么较小的数一样也能被“庇护”。

说了这么多废话，还没说到重点上呢。到底如何维护“庇护”的情况以及“庇护所”对应的那个 `vector` 呢？

考虑再定义两个 `vector`，分别命名为 $px$ 和 $py$，存储受到“庇护”的行和列的分别对应的集合。嗯，这个是很简单的，每当我们把一个数 $num$ 填入格子 $(i,j)$ 中时，就将 $i$ 塞进 $px$，$j$ 塞进 $py$。

接着是维护具体的“庇护所”。依然根据 $num$ 填入格子 $(i,j)$ 这个例子来看，我们发现了新的一行 $i$ 是被庇护的，这个时候遍历 $py$ 中所有列的编号如 $y$，只要 $(i,y)$ 这个格子还没有被使用，它就是一个空置的现成的“庇护所”了，这时候就要将 $(i,y)$ 格子放进存储“庇护所”的 `vector` 里了。同理，新列 $j$ 也会对应找 $x$，判断 $(x,j)$ 的情况而对应进行操作。

这些维护的步骤可以考虑写两个函数来处理。

于是这样我们就成功在均摊时间复杂度 $O(n \times m)$ 的情况下维护好了被“庇护”的行列情况，以及目前所有空置的“庇护所”了。那么我们就可以回到一开始那个问题了——如果某个 $num$ 既没有 $X_i = num$ 也没有 $Y_j = num$ 该填哪里呢？有“庇护所”情况后，这不就轻而易举了嘛，随便从“庇护所”集合里抓一个出来让 $num$ 进去不就得了。但是如果目前没有一个空置的“庇护所”，那么就只好无解咯。

最后输出即可。

这就是该题的全部做法咯，不算太难，重点在于“庇护”情况以及“庇护所”的维护。总体时间复杂度是 $O(n \times m)$ 的，可能带有个 $2$ 的常数。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 2e5+5;
int T,n,m,a[N],b[N],Nx,Ny;
vector<int> s[N],px,py;
vector<pii> D;bool flag;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void InsX(int x){
    for(int y:py)
        if(!s[x][y])D.pb({x,y});
    px.pb(x);return;
}
void InsY(int y){
    for(int x:px)
        if(!s[x][y])D.pb({x,y});
    py.pb(y);return;
}
int main(){
    T=read();
    while(T--){
        n=read(),m=read(),flag=0;
        px.clear(),py.clear();
        for(int i=1;i<=n;i++)s[i].resize(m+1);
        for(int i=1;i<=n;i++)
            for(int j=1;j<=m;j++)s[i][j]=0;
        for(int i=1;i<=n*m;i++)a[i]=0,b[i]=0;
        for(int i=1;i<=n;i++){int x=read();a[x]=i;}
        for(int i=1;i<=m;i++){int x=read();b[x]=i;}
        Nx=a[n*m],Ny=b[n*m];
        if(!Nx||!Ny){cout<<"No\n";continue;}
        px.pb(Nx),py.pb(Ny),s[Nx][Ny]=n*m;
        for(int x=n*m-1;x>=1;x--)
            if(a[x]&&b[x]){
                s[a[x]][b[x]]=x;
                InsX(a[x]),InsY(b[x]);
            }else if(a[x]||b[x]){
                if(a[x])s[a[x]][Ny]=x,InsX(a[x]);
                else s[Nx][b[x]]=x,InsY(b[x]);
            }else if(D.empty()){flag=1;break;}
            else{
                auto [i,j]=D.back();
                s[i][j]=x;D.pop_back();
            }
        if(flag){cout<<"No\n";continue;}
        cout<<"Yes\n";
        for(int i=1;i<=n;cout<<"\n"&&i++)
            for(int j=1;j<=m;j++)cout<<s[i][j]<<" ";
    }
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：yangzichen1203（UID 735509）
- 发布时间：2025-11-24 15:50
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/lfa8yd9k

这里提供一个简洁的做法。

对于所有的值，我们分 $3$ 类讨论：

$nm$：通过最大值可以直接找出，如果找不出则输出 No。

其他是行或列最大值的点：我们把它们直接填到 $nm$ 所在行列，显然这样是最优的，不会影响其他行列最大值。

其他数：从大到小填入，当前剩余位置 $\min(X_i,Y_j)$ 最大的一个位置，然后将其删去，显然这样也是最优的。

填完后，我们再 check 一遍，如果通过了，就输出答案，否则输出 No。

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define For(i,j,k) for(auto i=j;i<=k;i++)
#define dFor(i,j,k) for(auto i=j;i>=k;i--)
using namespace std;
#define MAXN 1000005
int n,m,x[MAXN],y[MAXN],posx[MAXN],posy[MAXN];
mt19937 Rand(time(0));
struct Node{
	int xx,yy;
	bool operator <(Node t)const{
		int a=min(x[xx],y[yy]),b=min(x[t.xx],y[t.yy]);
		if(a!=b) return a<b;
		if(xx!=t.xx) return xx<t.xx;
		return yy<t.yy;
	}
};
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	int T;
	cin>>T;
	while(T--){
		cin>>n>>m;
		For(i,1,n*m){
			posx[i]=posy[i]=0;
		}
		For(i,1,n){
			cin>>x[i];
			posx[x[i]]=i;
		}
		For(i,1,m){
			cin>>y[i];
			posy[y[i]]=i;
		}
		if(!posx[n*m]||!posy[n*m]){
			cout<<"No"<<endl;
			continue;
		}
		vector<vector<int>> ans(n+1);
		For(i,1,n){
			ans[i]=vector<int>(m+1);
		}
		set<Node> s;
		For(i,1,n){
			For(j,1,m){
				s.insert(Node{i,j});
			}
		}
		int maxx=posx[n*m],maxy=posy[n*m];
		dFor(i,n*m,1){
			if(posx[i]&&posy[i]){
				ans[posx[i]][posy[i]]=i;
				s.erase(Node{posx[i],posy[i]});
				continue;
			}
			if(posx[i]){
				ans[posx[i]][maxy]=i;
				s.erase(Node{posx[i],maxy});
				continue;
			}
			if(posy[i]){
				ans[maxx][posy[i]]=i;
				s.erase(Node{maxx,posy[i]});
				continue;
			}
		}
		dFor(i,n*m,1){
			if(!posx[i]&&!posy[i]){
				Node t=*s.rbegin();
				s.erase(t);
				ans[t.xx][t.yy]=i;
			}
		}
		bool flag=1;
		For(i,1,n){
			int Max=0;
			For(j,1,m){
				Max=max(Max,ans[i][j]);
			}
			if(Max!=x[i]){
				flag=0;
				break;
			}
		}
		For(j,1,m){
			int Max=0;
			For(i,1,n){
				Max=max(Max,ans[i][j]);
			}
			if(Max!=y[j]){
				flag=0;
				break;
			}
		}
		if(!flag){
			cout<<"No"<<endl;
			continue;
		}
		cout<<"Yes"<<endl;
		For(i,1,n){
			For(j,1,m){
				cout<<ans[i][j]<<' ';
			}
			cout<<endl;
		}
	}
	return 0;
}
```

:::

---

### 题解 3：AT_abc433_e [ABC433E] Max Matrix 2题解

- 作者：zpy12345（UID 920886）
- 发布时间：2025-12-10 16:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zvlaky3o

# [[ABC433E] Max Matrix 2](https://atcoder.jp/contests/abc433/tasks/abc433_e)
安利一下[我的博客](https://blog.csdn.net/weixin_46785057/article/details/155786897?sharetype=blogdetail&sharerId=155786897&sharerefer=PC&sharesource=weixin_46785057&spm=1011.2480.3001.8118)。

非常奇特~~猎奇~~的方法。
## 思路
考虑矩阵的位置 $(i,j)$，显然需要满足 $ans_{i,j}\le \min (X_i,Y_j)$。可以想到一个贪心：对于每个数 $x$，找到满足 $x \le \min (X_i,Y_j)$ 且 $\min (X_i,Y_j)$ 最小的位置 $(i,j)$，将 $x$ 填入位置 $(i,j)$。这样非常简单，但是会发现样例一的第三组数据炸掉了。当然，我们发现上述做法是有一定正确性的：如果我们从大到小枚举 $x$，那么如果 $x$ 出现在 $X_{p1}$ 或 $Y_{p2}$ 中（不同时出现），则按照我们的方法会把 $x$ 填入第 $p1$ 行或第 $p2$ 列中的位置（除非没有符合条件的位置，那样就是无解）。如果从小到大枚举，就可能有更小的 $x$ 把第 $p1$ 行或第 $p2$ 列中的位置占用了。这样会有问题，如果 $x$ 同时出现在 $X_{p1}$ 与 $Y_{p2}$ 中，那么 $x$ 的位置就是固定的，可是我们这里会把 $x$ 填到第 $p1$ 行或第 $p2$ 列中任意符合条件的位置，特判即可，或者我用了非常奇特~~猎奇~~的方法，在 $\min (X_i,Y_j)$ 相同的情况下优先将 $X_i=Y_j$ 的 $(i,j)$ 放在前面。
## 代码
我用的 set 维护，时间复杂度 $O(N^2\log_{}{N} )$，也许哪位大佬有更快的实现方案？
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int t,n,m,a[N],b[N];
struct node
{
	int x,l,r;
};
bool bj;
//bj的意义是:在set内部排序时,我们需要第13行的特判
//而在二分查找时,我们不需要第13行的特判
//很猎奇对吧,但是我没有想到其它语法(也许是我太菜了)
bool operator <(node x,node y)
{
	if(x.x==y.x&&!bj) return a[x.l]==b[x.r];//优先将Xi=Yj的位置放在前面
	return x.x<y.x;
}
multiset<node> s;
vector<int> ans[N];
bool check()//记得检查合不合法(可能有形如X,Y中全是n*m的"明显"不合法序列)
{
	for(int i=1;i<=n;i++)
	{
		int max1=0;
		for(int j=1;j<=m;j++) max1=max(max1,ans[i][j]);
		if(max1!=a[i]) return 0;
	}
	for(int i=1;i<=m;i++)
	{
		int max1=0;
		for(int j=1;j<=n;j++) max1=max(max1,ans[j][i]);
		if(max1!=b[i]) return 0;
	}
	return 1;
}
int main() 
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0); 
	cin>>t;
	while(t--)
	{
		cin>>n>>m;
		for(int i=1;i<=n;i++) cin>>a[i];
		for(int i=1;i<=m;i++) cin>>b[i];
		s.clear(),bj=0;
		for(int i=1;i<=n;i++)
			for(int j=1;j<=m;j++) s.insert({min(a[i],b[j]),i,j});
		bool flag=0;
		for(int i=1;i<=n;i++)
		{
			ans[i].push_back(0);
			for(int j=1;j<=m;j++) ans[i].push_back(0);
		}
		bj=1;
		for(int i=n*m;i>=1;i--)
		{
			auto x=s.lower_bound({i,0,0});
			if(x==s.end())
			{
				flag=1;
				break;
			}
			ans[(*x).l][(*x).r]=i,s.erase(x);
		}
		if(!flag&&check())
		{
			cout<<"Yes\n";
			for(int i=1;i<=n;i++)
			{
				for(int j=1;j<=m;j++) cout<<ans[i][j]<<" ";
				cout<<"\n";
			}
		}
		else cout<<"No"<<"\n";
		for(int i=1;i<=n;i++) ans[i].clear();
	}
	return 0;
}
```

---

### 题解 4：AT_abc433_e

- 作者：jojo222（UID 1046434）
- 发布时间：2025-11-30 06:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/01fsf2n1

热烈庆祝场切蓝。
### 思路
~~首先给出的 max 肯定是矩阵中存在的，且是最大的。~~

然后我们就可以先填 max。
- 如果行和列都存在，直接填那；
- 如果只有行存在，那么选一个满足 $X_i<Y_j$ 的格子填入 $X_i$；
- 如果只有列存在，同上。

剩下的空位按照 $\min(X_i,Y_j)$ 从小到大排序，剩下的数从小到大依次贪心填入。

为什么在只有行存在，那么选一个满足 $X_i<Y_j$ 的格子填入 $X_i$ 呢？因为 $X_i<Y_j$，所以所有候选格子的 $\min(X_i,Y_j)$ 相同，后续填入没有影响。

最后判断是否可行。很简单，因为填的已经最优了，按照题目原样判断即可。
### 核心代码
```
const int N=2e5+5;
int t, n, m, a[N], b[N], c[N], x[N], y[N];
bool vis[N];
int id(int x, int y) { return (x - 1) * m + y; }
bool cmp(int x, int y) { return a[x] < a[y]; }
bool check()
{
	memset(vis, 0, sizeof vis);
	rep(i, 1, n) rep(j, 1, m)
		if(vis[b[id(i, j)]]) return 0;
		else vis[b[id(i, j)]] = 1;
	rep(i, 1, n)
	{
		int mx = 0;
		rep(j, 1, m) mx = max(mx, b[id(i, j)]);
		if(mx != x[i]) return 0;
	}
	rep(i, 1, m)
	{
		int mx = 0;
		rep(j, 1, n) mx = max(mx, b[id(j, i)]);
		if(mx != y[i]) return 0;
	}
	return 1;
}
int main()
{
    read(t);
    while(t--)
    {
		read(n, m), readArr(x, n), readArr(y, m);
		memset(b, 0, sizeof b);
		memset(vis, 0, sizeof vis);
		rep(i, 1, n) rep(j, 1, m) a[id(i, j)] = min(x[i], y[j]), c[id(i, j)] = id(i, j);
		rep(i, 1, n) rep(j, 1, m)
			if(x[i] == y[j]) { b[id(i, j)] = x[i], vis[x[i]] = 1; break; }
		rep(i, 1, n) rep(j, 1, m)
			if(x[i] < y[j] && !vis[x[i]]) { b[id(i, j)] = x[i], vis[x[i]] = 1; break; }
		rep(i, 1, m) rep(j, 1, n)
			if(y[i] < x[j] && !vis[y[i]]) { b[id(j, i)] = y[i], vis[y[i]] = 1; break; }
		sort(Rng(c, n*m), cmp);
		int cnt = 1;
		rep(i, 1, n*m)
		{
			if(vis[b[c[i]]]) continue;
			while(vis[cnt]) cnt++;
			b[c[i]] = cnt++;
		}
		bool f = check();
		Flag(f);
		if(f) rep(i, 1, n)
			{
				rep(j, 1, m) write(b[id(i, j)], ' ');
				write('\n');
			}
	}
    return 0;
}
```

---

### 题解 5：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：wang_changyue（UID 996296）
- 发布时间：2025-11-30 09:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d1ls6s4c

先看在 $X$ 数组和 $Y$ 数组中都出现的数，并将其固定，然后枚举每个 $A_{i,j}$，若其可以成为行最大值或列最大值，则直接定义，否则枚举最大可以放的数，最后输出。
### 赛后代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
/*====================*/
const int N=1e6+10;
const int M=1e6+10;
const int P=1e6+10;
/*====================*/
const int INF=0x3f3f3f3f;
const int MOD=998244353;
/*====================*/
int n,m,a[N],b[N],c[N];
set<int> s;
/*====================*/
void Solve(){
	
	int flag=0;
	cin>>n>>m;
	s.clear();
	vector<vector<int> > ans(n+1,vector<int>(m+1,0));
	for(int i=1;i<=n*m;i++)s.insert(i),c[i]=0;
	for(int i=1;i<=n;i++)cin>>a[i],c[a[i]]++,s.erase(a[i]);
	for(int i=1;i<=m;i++)cin>>b[i],c[b[i]]++,s.erase(b[i]);
	for(int i=1;i<=n*m;i++)if(c[i]>2)flag=1;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			int k=min(a[i],b[j]);
			if(c[k]==1||a[i]==b[j]){
				ans[i][j]=k;
				c[k]=0;
				continue;
			}
			auto z=s.upper_bound(k);
			if(z==s.begin()){
				flag=1;
				break;
			}
			ans[i][j]=*prev(z);
			s.erase(*prev(z));
		}
	}
	if(flag)cout<<"No\n";
	else{
		cout<<"Yes\n";
		for(int i=1;i<=n;i++){
			for(int j=1;j<=m;j++)cout<<ans[i][j]<<" ";
			cout<<'\n';
		}
	}
}
/*====================*/
signed main(){
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	int T=1;cin>>T;
	while(T--){
		Solve();
	}
	return 0;
}
```

---

### 题解 6：ABC433E Max Matrix 2

- 作者：Lotus_Land（UID 554616）
- 发布时间：2026-01-02 09:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3y84jc1v

## 题意

给定整数 $N, M$，一个长度为 $N$ 的整数序列 $X = (X_1, X_2, \ldots, X_N)$，以及一个长度为 $M$ 的整数序列 $Y = (Y_1, Y_2, \ldots, Y_M)$。

请你判断是否存在一个 $N$ 行 $M$ 列的整数矩阵 $A$，满足以下所有条件。如果存在，构造出任意一个满足条件的矩阵 $A$。

- $1 \leq A_{i,j} \leq N \times M$。
- $A$ 中的元素互不相同。
- 第 $i(1\leq i\leq N)$ 行的最大值为 $X_i$。
- 第 $j(1\leq j\leq M)$ 列的最大值为 $Y_j$。

共有 $T$ 组测试数据。

- $1\leq T\leq 10^5$
  
- $1\leq N, M$

- 所有测试数据中 $\sum N\times M \leq 2\times 10^5$

- $1\leq X_i,Y_j\leq N\times M$

## 分析

首先 $X$ 和 $Y$ 中不能有重复数字，否则无解。

把 $X_i$ 分别排在每一行，再考虑 $Y$，发现 $X_i$ 如果放在第 $j$ 列，且比 $Y_j$ 大，那么就会造成矛盾。所以对 $X,Y$ 分别排序，要求 $X_i$ 所放列的 $Y_j$ 必须满足 $X_i\leq Y_j$。用双指针。如果没法确定每个 $X_i$ 所放的列，则无解。注意可以有多个 $X_i$ 放在同一列。

同理，确定每个 $Y_j$ 所放的行。 

剩下的 $A_{i,j}$ 有 $A_{i,j}\leq \min(X_i,Y_j)$，按 $\min(X_i,Y_j)$ 从小到大排序，把剩下的数填完。

[提交记录](https://atcoder.jp/contests/abc433/submissions/72139747)

---

### 题解 7：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：reinvnt（UID 1420984）
- 发布时间：2025-11-25 16:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l4l91jpy

## 前言
坏了，家里电脑时间慢了 20 秒。

看着电脑上的时间还有一分钟结束，我调出了这道题，到网站上—— 21:40:05。

以为是绝杀，结果是被绝杀。

~~好险，差点涨分了。~~

## Solution
首先从大到小依次枚举每一个数 $i$，对于每个数 $i$，会出现四种情况：

1. $\exists j \in [1,n]$ 满足 $i=X_j$ 并且 $\exists k \in [1,m]$ 满足 $i=Y_k$，那么我们将 $i$ 填到 $v_{j,k}$。

2. $\nexists j \in [1,n]$ 满足 $i=X_j$ 并且 $\nexists k \in [1,m]$ 满足 $i=Y_k$，这时我们需要快速找到一个符合条件的位置，我们考虑在每找到一个新的行或列时，将那一行或列中已经符合条件的点加入容器中，容器建议使用**队列**，在查找时依次判断队列头部的点是否被占用，直到找到一个未被占用的点并将数字放入该位置。

3. $\exists j \in [1,n]$ 满足 $i=X_j$ 并且 $\nexists k \in [1,m]$ 满足 $i=Y_k$，这时我们已经确定了行坐标，我们可以去枚举可行列坐标 $k$ 来将数字放入 $v_{j,k}$。

4. $\nexists j \in [1,n]$ 满足 $i=X_j$ 并且 $\exists k \in [1,m]$ 满足 $i=Y_k$，这时我们已经确定了列坐标，我们可以去枚举可行行坐标 $j$ 来将数字放入 $v_{j,k}$。

输出 No 的情况：

1. 分讨中的第二种情况队列为空，即没有可行点。
2. 分讨中的第三种情况遍历完了 cudy 却未找到可行列，即没有可行位置。
3. 分讨中的第四种情况遍历完了 cudx 却未找到可行行，即没有可行位置。

这种做法的时间复杂度为 $O(nm)$，可以通过本题。
## Code
```cpp
#include<bits/stdc++.h>

#define hyc_qcz_jmr_baoyouwo_AC
#define zty_AK_ABC_433

#define int long long
#define made_by_ztyroy return 0;

#define rep(i,f,s) for(int i=f;i<=s;i++)
#define fep(i,f,s) for(int i=f;i<s;i++)
#define per(i,f,s) for(int i=f;i>=s;i--)
#define pef(i,f,s) for(int i=f;i>s;i--)

namespace FastIO{
	template <typename T> inline void read(T &x){
		x=0;
		T f=1;
		T c=getchar();
		for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
		for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);
		x*=f;
	}
	template <typename T> void print(T x){
		if(x<0)x=-x,putchar('-');
		if(x>9)print(x/10);
		putchar((x%10)^48);
	}
}

using namespace std;
using namespace FastIO;
int T,n,m,x,xx[200001],yy[200001];
vector<int>v[200001],cudx,cudy;
queue<pair<int,int> >q;
/*
cudx存的是当前可行的行坐标
cudy存的是当前可行的列坐标
q为可选点集合
xx[i]表示第i个点是否是某一行的最大值，如果是，存的就是行坐标，否则为0
yy[i]表示第i个点是否是某一列的最大值，如果是，存的就是列坐标，否则为0
v[i][j]存的是位置(i,j)放的数的编号
*/
bool flag;
void solve(){
	read(n);
	read(m);
	rep(i,1,n*m){
		xx[i]=yy[i]=0;//多测清空
	}
	rep(i,1,n){
		read(x);
		v[i].clear();//多测清空
		v[i].emplace_back(x);
		rep(j,1,m){
			v[i].emplace_back(0);
		}
		xx[x]=i;
	}
	v[0].clear();//多测清空
	v[0].emplace_back(0);
	rep(i,1,m){
		read(x);
		v[0].emplace_back(x);
		yy[x]=i;
	}
	cudx.clear();//多测清空
	cudy.clear();//多测清空
	while(!q.empty()){
		q.pop();//多测清空
	}
	per(i,n*m,1){
		flag=1;
		if(xx[i]!=0&&yy[i]!=0){//第一种情况
			v[xx[i]][yy[i]]=i;
			flag=0;
			cudx.emplace_back(xx[i]);//将当前行放入可行行中
			cudy.emplace_back(yy[i]);//将当前列放入可行列中
			for(auto j:cudy){
				q.push({xx[i],j});//放入可行点队列中
			}
			for(auto j:cudx){
				q.push({j,yy[i]});//放入可行点队列中
			}
		}
		else if(xx[i]==0&&yy[i]==0){//第二种情况
			while(!q.empty()&&v[q.front().first][q.front().second]!=0){//寻找为空的点
				q.pop();
			}
			if(q.empty()){
				
			}
			else{
				flag=0;
				v[q.front().first][q.front().second]=i;
				q.pop();
			}
		}
		else if(xx[i]!=0&&yy[i]==0){//第三种情况
			for(auto j:cudy){
				if(v[xx[i]][j]==0){
					v[xx[i]][j]=i;
					flag=0;
					break;
				}
			}
			if(flag==0){
				cudx.emplace_back(xx[i]);//将当前行放入可行行中
				for(auto j:cudy){
					q.push({xx[i],j});//放入可行点队列中
				}	
			}
		}
		else if(xx[i]==0&&yy[i]!=0){//第四种情况
			for(auto j:cudx){
				if(v[j][yy[i]]==0){
					v[j][yy[i]]=i;
					flag=0;
					break;
				}
			}
			if(flag==0){
				cudy.emplace_back(yy[i]);//将当前列放入可行行中
				for(auto j:cudx){
					q.push({j,yy[i]});//放入可行点队列中
				}
			}
		}
		if(flag==1){//操作中出现问题，输出No
			printf("No\n");
			return ;
		}
	}
	printf("Yes\n");
	rep(i,1,n){
		rep(j,1,m){
			print(v[i][j]);
			putchar(' ');
		}
		putchar('\n');
	}
}
signed main(){
	hyc_qcz_jmr_baoyouwo_AC
	zty_AK_ABC_433
	read(T);
	rep(i,1,T){
		solve();
	}
	made_by_ztyroy
}
```
**本文制作不易，给个赞吧！**

**若发现有错，私。**

---

### 题解 8：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：int4399（UID 977901）
- 发布时间：2025-11-24 20:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3wyvfw2u

赛后补题解。

题意：给你一个长为 $n$ 的序列 $X$ 和一个长为 $m$ 的序列 $Y$，让你构造一个 $n\times m$ 的矩形 $a$，满足：$\forall 1\le i\le n,\max\limits_{j=1}^m a_{i,j}=X_i,\forall 1\le j\le m,\max\limits_{i=1}^n a_{i,j}=Y_j$。并且所有 $a$ 构成一个 $n\times m$ 的排列。

一个显然的贪心思路是从大到小依次放这个数，如果它在 $X$ 和 $Y$ 中都出现过，扔到交点上就不用管了。发现这样能处理的元素太有限了，考虑拓展。

从 $n\times m$ 倒序枚举每一个数，

- 如果 它在 $X$ 和 $Y$ 中都出现过，扔到交点。
- 否则如果没有出现，扔到自由格子上。称一个格子是自由格子，当且仅当该行和该列均已出现最大值。
- 否则如果只出现在 $X$ 或 $Y$ 中，填到那一固定行/列中，然后新增自由格子。

然后判无解，发现无解的几个充分条件：

- $X$ 和 $Y$ 的最大值不为 $n\times m$。
- $X$ 或 $Y$ 中有重复元素。

然后就按上述流程模拟即可，如果填不了就判无解即可。

代码：
```
#include<bits/stdc++.h>
#define P pair<int,int>
#define F first
#define S second
using namespace std;
const int N=2e5+5;
int n,m,T,x[N],y[N],sx[N],sy[N];
bool cmp(P a,P b){return a.F==b.F?a.S>b.S:a.F>b.F;}
void solve(){
    cin>>n>>m;
    for(int i=1;i<=n;i++) cin>>x[i],sx[i]=x[i];
    for(int j=1;j<=m;j++) cin>>y[j],sy[j]=y[j];
    sort(sx+1,sx+1+n);sort(sy+1,sy+1+m);
    for(int i=1;i<n;i++) if(sx[i]==sx[i+1]){cout<<"No\n";return;}
    for(int j=1;j<m;j++) if(sy[j]==sy[j+1]){cout<<"No\n";return;}
    if(sx[n]!=sy[m]){cout<<"No\n";return;}
    vector<P> rx,ry;
    for(int i=1;i<=n;i++) rx.push_back({x[i],i});
    for(int j=1;j<=m;j++) ry.push_back({y[j],j});
    sort(rx.begin(),rx.end(),cmp);sort(ry.begin(),ry.end(),cmp);
    vector<vector<int>> a(n+1,vector<int>(m+1));vector<P> freec;vector<int> rord,cord;
    int pi=0,pj=0,rc=0,cc=0;
    for(int v=n*m;v>=1;--v){
        bool ir=(pi<n&&rx[pi].F==v),ic=(pj<m&&ry[pj].F==v);
        if(ir&&ic){
            rord.push_back(rx[pi].S);pi++;rc++;
            cord.push_back(ry[pj].S);pj++;cc++;
            int r=rord[rc-1],c=cord[cc-1];
            a[r][c]=v;
            for(int k=0;k<cc-1;k++) freec.push_back({r,cord[k]});
            for(int k=0;k<rc-1;k++) freec.push_back({rord[k],c});
        }else if(ir){
            if(!cc){cout<<"No\n";return;}
            rord.push_back(rx[pi].S);pi++;rc++;
            int r=rord[rc-1],c=cord[cc-1];
            a[r][c]=v;
            for(int k=0;k<cc-1;k++) freec.push_back({r,cord[k]});
        }else if(ic){
            if(!rc){cout<<"No\n";return;}
            cord.push_back(ry[pj].S);pj++;cc++;
            int r=rord[rc-1],c=cord[cc-1];
            a[r][c]=v;
            for(int k=0;k<rc-1;k++) freec.push_back({rord[k],c});
        }else{
            if(freec.empty()){cout<<"No\n";return;}
            auto p=freec.back();freec.pop_back();
            a[p.F][p.S]=v;
        }
    }cout<<"Yes\n";for(int i=1;i<=n;i++)for(int j=1;j<=m;j++)cout<<a[i][j]<<(j==m?'\n':' ');
}
int main(){
    cin>>T;
    while(T--) solve();
    return 0;
}
```

---

### 题解 9：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：Rainsleep（UID 666796）
- 发布时间：2025-11-24 17:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sad2gn3d

[博客园](https://www.cnblogs.com/Rainsheep/p/19261889)。思路很快就出了，但是代码很难写。首先把无解的情况判掉，当存在值在 $X, Y$ 其中之一出现了两次及以上显然无解（因为填的是排列），然后考虑从后往前填数，因为这样的限制是最多的，假设当前填到数 $v$：
+ 当存在 $X_i = v, Y_j = v$ 时，直接把 $v$ 填到 $A_{i, j}$。
+ 当存在 $X_i = v$ 时，任取一个 $j$ 满足 $Y_j > v$，填到 $A_{i, j}$。
+ 当存在 $Y_j = v$ 时，任取一个 $i$ 满足 $X_i > v$，填到 $A_{i, j}$。

因为我们从后往前填，所以能填数的地方会越来越多，因此只要满足上面的条件，就能随便填。实现方式很多。复杂度 $O(nm)$。

---

### 题解 10：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：tianhaovo（UID 1235008）
- 发布时间：2025-11-22 22:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0kyad2so

赛后 20 分钟才写完，写了快 50 分钟，好恶心的一道题。痛失第一次六题呜呜呜。

注意到 $n\cdot m$ 个数都要填进矩阵里，每个数都要填一次，考虑时光倒流，这样一个点（没有约束的点）能被自由地填，当且仅当其所在行和列都已经有数填过，这样就保证了所有行和列都满足限制。每个数填上后，给其所在的行/列打个标记，代表这行/列的点能被填。

每个数可以分为四种情况：
1. 行和列同时被约束；
2. 行被约束而列没有；
3. 列被约束而行没有；
4. 没有约束。

对于第一种情况，该数只能填在该行列的交点上。第二种和第三种，需要在对应的行/列中找一个被标记过一次的点来填。第四种情况则需要找一个行/列都被标记的点来填。现在只需要模拟以上过程即可。这个模拟还是挺考验大家的代码能力的。这里是我的[代码](https://atcoder.jp/contests/abc433/submissions/71173294)，可以参考一下。

大概思路就是用一个队列记自由点（行列都被标记的点），一个 set 记每行/列有哪些被标记过一次的点（其实不用 set ，因为每行/列只会找一个这种点填），$visx_i,visy_i$ 记第 $i$ 行/第 $i$ 列是否被标记，按照模拟过程维护这些东西就行。

---

### 题解 11：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-07 20:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oylwl99e

> 给出 $n,m$，你需要构造一个 $n \times m$ 的矩阵，其中每行的最大值为 $r_i$，每列的最大值为 $c_i$。要求矩阵中元素构成 $1 \sim nm$ 的排列。给出构造或报告无解。
>
> 多测，$\sum nm \le 2 \times 10^5$，2 秒，1024 MB。

观察性质起手，有如下几个显然的观察：

- 若一个数在 $r_i$ 或 $c_i$ 中出现 $\ge 2$ 次则无解。
- 若一个数在 $r_i$ 和 $c_i$ 中都出现，则可以确定这个数的位置。称这类数为一类数。
- 全局最大值 $nm$ 必然为一类数，否则无解。

考虑本题的思路：

1. 枚举值，填入对应格子；
2. 枚举格子，找到对应的值。

这两种方法在本题中都会用到。下面我们先采用第一种思路：

首先，我们将所有一类数填入。然后考虑在 $r_i$ 和 $c_i$ 中出现恰好一次的数，称其为二类数。考虑二类数的约束，其需要填入某个特定行列，且不能破坏其他位置的约束。

注意到，二类数的数目不会超过 $n+m-1$ 个。因此有较为巧妙的构造：钦定另一个不确定的维度与数 $nm$ 相同。如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/b7wc40yd.png)

对于蓝色的二类数，其列数已经确定（即图中蓝线），此时将其行钦定为与 $nm$ 相同（即图中红色横线）。

通过这种操作，可以将所有二类数归位。接下来还有一种两维都不确定的数，称之为三类数。

此时我们换一个视角，使用思路二。对于格子 $(x,y)$，其能填入三类数 $v$ 的充要条件为 $v<r_x \land v<c_y \iff v < \min(r_x,c_y)$。从大到小枚举三类数，然后将格子按 $\min(r_x,c_y)$ 排序依次配对即可。

过程中注意判定无解。复杂度 $O(nm \log nm)$。

```cpp line-numbers
const int N = 2e5 + 5;
using node = pair<int, int>;
int n, m, r[N], c[N], rp[N], cp[N];

void _main() {
    cin >> n >> m;
    fill(rp + 1, rp + n * m + 1, -1), fill(cp + 1, cp + n * m + 1, -1);
    for (int i = 1; i <= n; i++) cin >> r[i];
    for (int i = 1; i <= m; i++) cin >> c[i];
    for (int i = 1; i <= n; i++) {
        if (rp[r[i]] != -1) return cout << "No\n", void();
        rp[r[i]] = i;
    }
    for (int i = 1; i <= m; i++) {
        if (cp[c[i]] != -1) return cout << "No\n", void();
        cp[c[i]] = i;
    }
    if (rp[n * m] == -1 || cp[n * m] == -1) return cout << "No\n", void();
    vector<vector<int>> a(n + 5, vector<int>(m + 5, -1));
    set<int> st;
    for (int i = 1; i <= n * m; i++) st.emplace(i);
    for (int i = 1; i <= n * m; i++) {
        if (rp[i] != -1 && cp[i] != -1) {
            if (a[rp[i]][cp[i]] != -1) return cout << "No\n", void();
            a[rp[i]][cp[i]] = i, st.erase(i);
        }
    }
    for (int i = n * m - 1; i >= 1; i--) {
        if (rp[i] != -1 && cp[i] == -1) {
            if (a[rp[i]][cp[n * m]] != -1) return cout << "No\n", void();
            a[rp[i]][cp[n * m]] = i, st.erase(i);
        } 
        if (cp[i] != -1 && rp[i] == -1) {
            if (a[rp[n * m]][cp[i]] != -1) return cout << "No\n", void();
            a[rp[n * m]][cp[i]] = i, st.erase(i);
        }
    }
    vector<node> vec;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (a[i][j] == -1) vec.emplace_back(i, j);
        }
    }
    sort(vec.begin(), vec.end(), [](const node& a, const node& b) -> bool {
        return min(r[a.first], c[a.second]) > min(r[b.first], c[b.second]);
    });
    for (auto [x, y] : vec) {
        int v = *st.rbegin(); st.erase(--st.end());
        if (v > r[x] || v > c[y]) return cout << "No\n", void();
        a[x][y] = v;
    }
    cout << "Yes\n";
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) cout << a[i][j] << ' ';
        cout << '\n';
    }
} 
```

---

### 题解 12：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：_Weslie_（UID 511959）
- 发布时间：2025-11-25 09:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ui8736mn

退役前最后一场 ABC 吧。

## Solution AT_abc433_e

先把行和列拆开。

我们对于一个行的数组，给它排序。由于一行必然要填 $m$ 个数，也就是说对于 $a_i$ 如果没有 $m$ 个小于等于 $a_i$ 的数显然无解。设 $a_i$ 排序之后位置是 $p$，则 $\le a_i$ 的数的个数为 $a_i-(p-1)m$（前面 $p-1$ 行，每行都要用 $m$ 个）。

对于列其实也差不多，给它排序，如果没有 $n$ 个小于等于 $b_i$ 的数无解。

然后因为一个数不能同时出现在两行或者两列，所以 $a_i$ 必须互异，否则无解。

然后你考虑开始填数。

- 先把限制最强的填了：如果 $a_i=b_j=x$，则直接把 $x$ 填到 $(i,j)$。
- 然后填次强的：如果 $a_i=x$，找到一个 $b_j>x$ 且 $(i,j)$ 还没有被填的位置填上 $x$。对于列同理，找到一个 $a_i>x$ 且还没有被填数的位置填上 $x$ 即可。
- 然后还剩下一些位置没有被填。我们考虑：$\min(a_i,b_j)$ 越小，可以填的数越少，限制越强。综上，我们把没有填的位置塞进一个 `vector` 里，然后按照 $\min(a_i,b_j)$ 排序，然后从 $1$ 开始，双指针遍历：
  
   - 如果当前的数还没有被用，则把这个数填到这个位置里，然后换到下一个数。
   - 如果当前的数已经被用了，直接换到下一个数。

不难发现这样是最能满足这些限制的方案。

但是你会 WA $5$ 个点。原因是，给你一组 hack：

```
1
2 2
2 4
2 4
```

你可能会输出

```
2 1
3 4
```

也可能输出

```
2 3
1 4
```

但是这两个都是不符合条件的。所以填完之后，我们再检查一遍，如果还是不满足，就无解了。
::::success[Code]

```
#include<bits/stdc++.h>
using namespace std;
const int N=400005;
#define fi first
#define se second
vector<int>ans[N];
int p[N],q[N],a[N],b[N],vis[N];
int n,m;
vector<pair<int,pair<int,int> > >g;
void solve(){
    cin>>n>>m;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        p[i]=a[i];
        ans[i].clear();
        ans[i].resize(m+1);
    }
    for(int i=1;i<=m;i++){
        cin>>b[i];
        q[i]=b[i];
    }
    for(int i=1;i<=n*m;i++)vis[i]=0;
    sort(p+1,p+n+1);
    sort(q+1,q+m+1);
    for(int i=1;i<=n;i++){
        if(p[i]-(i-1)*m<m){
            cout<<"No\n";
            return;
        }
        if(p[i]==p[i-1]){
            cout<<"No\n";
            return;
        }
    }
    for(int i=1;i<=m;i++){
        if(q[i]-(i-1)*n<n){
            cout<<"No\n";
            return;
        }
        if(q[i]==q[i-1]){
            cout<<"No\n";
            return;
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(a[i]==b[j]){
                ans[i][j]=a[i];
                vis[a[i]]=1;
            }
        }
    }
    for(int i=1;i<=n;i++){
        if(vis[a[i]])continue;
        for(int j=1;j<=m;j++){
            if(ans[i][j]==0){
                if(b[j]>a[i]){
                    ans[i][j]=a[i];
                    vis[a[i]]=1;
                    break;
                }
            }
        }
    }
    for(int j=1;j<=m;j++){
        if(vis[b[j]])continue;
        for(int i=1;i<=n;i++){
            if(ans[i][j]==0){
                if(a[i]>b[j]){
                    ans[i][j]=b[j];
                    vis[b[j]]=1;
                    break;
                }
            }
        }
    }
    g.clear();
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(!ans[i][j]){
                g.push_back(make_pair(min(a[i],b[j]),make_pair(i,j)));
            }
        }
    }
    sort(g.begin(),g.end());
    int i=1;
    for(auto t:g){
        int x=t.se.fi,y=t.se.se;
        while(i<=n*m&&vis[i])i++;
        ans[x][y]=i;i++;
    }
    for(int i=1;i<=n;i++){
        int mx=0;
        for(int j=1;j<=m;j++)mx=max(mx,ans[i][j]);
        if(mx!=a[i]){
            cout<<"No\n";
            return;
        }
    }
    for(int j=1;j<=m;j++){
        int mx=0;
        for(int i=1;i<=n;i++){
            mx=max(mx,ans[i][j]);
        }
        if(mx!=b[j]){
            cout<<"No\n";
            return;
        }
    }
    cout<<"Yes\n";
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            cout<<ans[i][j]<<' ';
        }
        cout<<'\n';
    }
}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    int T;cin>>T;
    while(T--)solve();
}
```
::::

---

### 题解 13：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：lzbzl（UID 973789）
- 发布时间：2025-11-25 09:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5ab8ffls

## E Max Matrix 2
### 题意
给定一个长度为 $n$ 的序列 $x$ 和一个长度为 $m$ 的序列 $y$，判断能否找到满足以下条件的矩阵 $A$：

- $1 \le A_{i,j} \le n \times m$。
- 所有 $A_{i,j}$ 都是矩阵中唯一的正整数。
- $\max_{1 \le j \le m}A_{i,j}=x_i(1 \le i \le n)$。
- $\max_{1 \le i \le n}A_{i,j}=y_j(1 \le j \le m)$。

若存在该矩阵则输出 `Yes` 后输出它，否则输出 `No`。
### 思路
首先判断哪些数的位置是固定的。当一个数同时在 $x_i$ 和 $y_j$ 中出现过，则说明他的位置只能是 $(i,j)$。若一个数只在 $x_i$ 或 $y_j$ 中出现，则它可以选择任意一个满足条件的格子，若一个数没在两个数组中出现过，则随机找一个可以填的格子填上即可。用数组 $p_i$ 维护数 $i$ 可以填的位置，队列 $Q$ 维护可以任意填数的位置。当 $i$ 被填完后将所有不等于 $i$ 位置的 $p_i$ 都加入 $Q$ 中。

代码：
```cpp
//
//  main.cpp
//  Zak's_file
//
//  Created by Timera Zak on 28.03.2023.
//
#include<bits/stdc++.h>
#define int long long
#define inf 0x3f3f3f3f3f3f3f3f
#define mod 1000000007
#define pii pair<int,int>
#define fir first
#define sec second
using namespace std;

const int N=2e5+5;

int T,n,m,x[N],y[N];

int px[N],py[N],G[N];

vector<pii>pre[N];

queue<pii>Q;

int p(int x,int y){return m*(x-1)+y;}

void solve()
{
    for(int i=1;i<=n*m;i++)px[i]=py[i]=-1;
    for(int i=1;i<=n;i++)
        if(px[x[i]]!=-1)
        {
            puts("No");
            return;
        }
        else px[x[i]]=i;
    for(int i=1;i<=m;i++)
        if(py[y[i]]!=-1)
        {
            puts("No");
            return;
        }
        else py[y[i]]=i;
    for(int i=1;i<=n*m;i++)G[i]=-1;
    for(int i=1;i<=n*m;i++)pre[i].clear();
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
            pre[min(x[i],y[j])].push_back(make_pair(i,j));
    while(!Q.empty())Q.pop();
    for(int i=n*m;i;i--)
    {
        if(px[i]==-1 && py[i]==-1)
        {
            if(Q.empty())
            {
                puts("No");
                return;
            }
            pii pos=Q.front();
            Q.pop();
            G[p(pos.fir,pos.sec)]=i;
            for(auto a : pre[i])Q.push(a);
            pre[i].clear();
        }
        else if((px[i]==-1 && py[i]!=-1) || (px[i]!=-1 && py[i]==-1))
        {
            if(pre[i].size()==0)
            {
                puts("No");
                return;
            }
            pii pos=pre[i][0];
            G[p(pos.fir,pos.sec)]=i;
            for(auto a : pre[i])
                if(a!=pos)Q.push(a);
            pre[i].clear();
        }
        else
        {
            pii pos=make_pair(px[i],py[i]);
            G[p(pos.fir,pos.sec)]=i;
            for(auto a : pre[i])
                if(a!=pos)Q.push(a);
            pre[i].clear();
        }
    }
    puts("Yes");
    for(int i=1;i<=n;i++,puts(""))
        for(int j=1;j<=m;j++)
            cout<<G[p(i,j)]<<" ";
}

signed main()
{
    // ios::sync_with_stdio(false);
    // cin.tie(0),cout.tie(0);
    cin>>T;
    while(T--)
    {
        cin>>n>>m;
        for(int i=1;i<=n;i++)cin>>x[i];
        for(int i=1;i<=m;i++)cin>>y[i];
        solve();
    }


    return 0;
}
```

---

### 题解 14：题解：AT_abc433_e [ABC433E] Max Matrix 2

- 作者：_OnikataKayoko_（UID 338147）
- 发布时间：2025-11-24 15:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2jg4dwq4

码农题。

从 $n\times m$ 到 $1$ 挨个填入，如果对于某个数，他是某一行或者某一列的最大值，那么直接填入某行或某列即可。

如果它不是任何一行的最大值，那么找到一个已经被填入最大值的某行的一个位置即可（注意如果列有要求也要满足），列的情况同理，可以用若干个 `set` 维护。

注意判断若干无解情况：

- 如果有两行或两列的最大值是同一个数，那么不可能填出来，直接输出 `No`；
- ~~如果有某行或某列已经被填进最大值了，却还要往里填最大值，直接输出 `No`~~（实际上根本不会出现这种情况，但我代码里写了）；
- 如果没有可以填的位置了，直接输出 `No`。

```cpp
#include <iostream>
#include <set>
using namespace std;
const int N = 2e5 + 5;
int n, m, a[N], x[N], y[N], b[N], c[N];
int id(int x, int y) { return (x - 1) * m + y; }
bool vr[N], vc[N];
set<int> u[N], v[N], r;
void del(int row, int col) {
    u[row].erase(col);
    v[col].erase(row);
    if (u[row].empty())
        r.erase(row);
}
void addrow(int row) {
    for (int i = 1; i <= m; i++) {
        if (!vc[i])
            continue;
        u[row].insert(i);
        v[i].insert(row);
    }
    if (!u[row].empty())
        r.insert(row);
    vr[row] = true;
}
void addcol(int col) {
    for (int i = 1; i <= n; i++) {
        if (!vr[i])
            continue;
        v[col].insert(i);
        u[i].insert(col);
        r.insert(i);
    }
    vc[col] = true;
}
void solve() {
    // cerr << "==========\n";
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
        cin >> x[i];
    for (int i = 1; i <= m; i++)
        cin >> y[i];
    fill(a + 1, a + n * m + 1, 0);
    fill(b + 1, b + n * m + 1, 0);
    fill(c + 1, c + n * m + 1, 0);
    fill(vr + 1, vr + n + 1, false);
    fill(vc + 1, vc + m + 1, false);
    for (int i = 1; i <= n; i++)
        u[i].clear();
    for (int i = 1; i <= m; i++)
        v[i].clear();
    r.clear();
    for (int i = 1; i <= n; i++) {
        if (b[x[i]]) {
            cout << "No\n";
            return;
        }
        b[x[i]] = i;
    }
    for (int i = 1; i <= m; i++) {
        if (c[y[i]]) {
            cout << "No\n";
            return;
        }
        c[y[i]] = i;
    }
    for (int i = n * m; i >= 1; i--) {
        int row = b[i], col = c[i];
        // cerr << i << ":(" << row << "," << col << ")\n";
        if (!row && !col) {
            if (r.empty()) {
                cout << "No\n";
                return;
            }
            row = *r.begin();
            col = *u[row].begin();
        } else {
            if (!col) {
                if (vr[row]) {
                    cout << "No\n";
                    return;
                }
                addrow(row);
                if (u[row].empty()) {
                    cout << "No\n";
                    return;
                }
                col = *u[row].begin();
            } else if (!row) {
                if (vc[col]) {
                    cout << "No\n";
                    return;
                }
                addcol(col);
                if (v[col].empty()) {
                    cout << "No\n";
                    return;
                }
                row = *v[col].begin();
            } else {
                if (vr[row] || vc[col]) {
                    cout << "No\n";
                    return;
                }
                addrow(row);
                addcol(col);
            }
        }
        // cerr << i << ":(" << row << "," << col << ") [final]\n";
        del(row, col);
        a[id(row, col)] = i;
    }
    cout << "Yes\n";
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++)
            cout << a[id(i, j)] << " ";
        cout << "\n";
    }
}
int main() {
    int t;
    cin >> t;
    while (t--)
        solve();
    return 0;
}
```

---

