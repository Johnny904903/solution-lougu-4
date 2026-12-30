# AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc219_c

## 题目描述

**注意：本题与问题 G 的设定几乎相同，题目陈述的不同之处以粗体标出。**

有一个由 $H$ 行 $W$ 列组成的地下公寓。第 $i$ 行第 $j$ 列的格子表示为格子 $(i, j)$。

地下公寓的入口在格子 $(1,1)$。

地下公寓内有 $N$ 扇门。第 $k$ 扇门位于格子 $(A_k, B_k)$。

在地下公寓内，推销员可以按照任意顺序、任意多次执行以下两种移动方式：

- 他可以从当前格子水平移动到邻近的格子（左或右移动一格），该操作花费 $1$。
- 如果他当前所在的格子在第 $1$ 列或第 $W$ 列，可以**乘电梯**垂直移动到相邻的格子（向上或向下移动一格），该操作的花费是 $\mathbf{0}$。

他的目标是从格子 $(1,1)$ 出发，通过重复上述的移动方式，至少访问所有有门的 $N$ 个格子各一次，最后回到格子 $(1,1)$。

请你求出完成这一目标所需的最小总代价。

## 输入格式

输入从标准输入读入，格式如下：

> $H$   $W$  $N$  $A_1$   $B_1$  $ \vdots $  $A_N$   $B_N$

## 输出格式

输出一行一个整数，表示答案。

## 样例

### 样例输入 #1

```text
6 8
7
1 4
2 2
2 7
3 1
6 3
6 4
6 6
```

### 样例输出 #1

```text
18
```

### 样例输入 #2

```text
1000000000 1000000000
2
888888888 600000000
1000000000 700000000
```

### 样例输出 #2

```text
1999999998
```

## 提示

### 样例解释 1

可以按以下方式移动，使总代价为 $18$：

- 从格子 $(1,1)$ 出发。
- 从 $(1,1)$ 向下走 $1$ 格，再向右走 $1$ 格，到达 $(2,2)$（花费 $1$）。
- 从 $(2,2)$ 向左走 $1$ 格，再向下走 $1$ 格，到达 $(3,1)$（花费 $1$）。
- 从 $(3,1)$ 向下走 $3$ 格，再向右走 $2$ 格，到达 $(6,3)$（花费 $2$）。
- 从 $(6,3)$ 向右走 $1$ 格，到达 $(6,4)$（花费 $1$）。
- 从 $(6,4)$ 向右走 $2$ 格，到达 $(6,6)$（花费 $2$）。
- 从 $(6,6)$ 向右走 $2$ 格，再向上走 $4$ 格，再向左走 $1$ 格，到达 $(2,7)$（花费 $3$）。
- 从 $(2,7)$ 向右走 $1$ 格，再向上走 $1$ 格，再向左走 $4$ 格，到达 $(1,4)$（花费 $5$）。
- 从 $(1,4)$ 向左走 $3$ 格，到达 $(1,1)$（花费 $3$）。

### 数据范围

- $1 \leq H \leq 10^9$
- $2 \leq W \leq 10^9$
- $1 \leq N \leq 3 \times 10^5$
- $1 \leq A_k \leq H$
- $1 \leq B_k \leq W$
- $(A_1, B_1), \dots, (A_N, B_N)$ 各不相同。
- 所有输入都是整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：Nova_Kite（UID 1064195）
- 发布时间：2026-05-13 19:35
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/f7sfn1m5

## 题意简要

现在你有一个 $n \times m$ 的网格，矩阵中散布着若干个点，你在网格内部可以任意的往左右两边走，走一步的花费为 $1$；但只能在第一列或者第 $m$ 列才可以选择上下走，每走一步的贡献为 $0$，现在问你从点 $(1,1)$ 出发如何用最少的花费收集到所有的点并返回到 $(1,1)$。

## 题目思路

观察到网格的 $n,m$ 都是 $10^9$ 级别的，直接搜索显然不对，并且这种数据范围对于 DP 的状态也不太好设，所以本题的正解应该是贪心。

既然上下移动是没有贡献的，那么我们可以将行离散化，每一行存储这一行有哪些节点。初始时的 $ans$ 定义为每次都从左边出发，再从左边回来，拿到本行的点的花费之和，贡献为 $\sum _{i=1} ^n (h_{i,cnt_i}-1) \times 2$，这是不考虑从 $m$ 列升降的唯一一种情况。

接下来是考虑第 $m$ 列的情况。这时，每一行的贡献就可以拆成左半部分（从左来回左去）和右半部分（从右来回右去），大大减少，贡献为 $\min _{j=0} ^{cnt_i} (h_{j}-1) \times 2+(m-h_{j+1}) \times 2$。那么问题来了，我们如何去到第 $m$ 列再回来呢？我们可以钦定花费最大的两行表示一去一回，这两行上面的点我们也就不用考虑。其贡献就变成了 $(m-1) \times 2$。但我们会发现即使这样，依然有效一些行的花费大于直接走过去的花费，所以我们每次再把贡献最大的两个行拿出来，钦定他们也组成一条来回的路线，这样不断更新答案，直到剩余的行的数量小于 $1$ 时停止即可。

关于本题正确性的感性证明：

每一行要想拿到所有的点，无非三种情况：

1. 直接从一端全部拿走，再回到原处。
2. 从左边起只拿一部分然后会到原处，再从右边起拿走剩下一部分回到原处。
3. 直接从一端走到另一端。

我们发现每一行的最优情况在分类讨论中都有体现，因此得证。

## 代码时间

```c++
#include<bits/stdc++.h>
#define int long long
#define pir pair<int,int>
using namespace std;
typedef long long ll;
const int N=5e5+5;

inline ll read()
{
	ll x=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-') f=-1;c=getchar();}
	while(c>='0'&&c<='9'){x=x*10+c-'0';c=getchar();}
	return x*f;
}

int n,hh,ww,a[N],b[N];
ll ans=0,lsh[N],noww;
vector<int> l[N],h[N];
priority_queue<pir> q;

void work(){
	hh=read(),ww=read();
	n=read();
	for(int i=1;i<=n;i++){
		a[i]=read(),b[i]=read();
		lsh[i]=a[i];
	}
	sort(lsh+1,lsh+n+1);
	int cntt=unique(lsh+1,lsh+n+1)-(lsh+1);
	for(int i=1;i<=n;i++){
		a[i]=lower_bound(lsh+1,lsh+cntt+1,a[i])-lsh;
		h[a[i]].push_back(b[i]);
	}
	for(int i=1;i<=n;i++){
		if(!h[i].size()) continue;
		sort(h[i].begin(),h[i].end());
		ll now=(ww-h[i][0])*2;
		for(int j=0;j<(int)h[i].size();j++){
			int op1=(h[i][j]-1)*2;
			int op2;
			if(j==(int)h[i].size()-1) op2=0;
			else op2=(ww-h[i][j+1])*2;
			now=min(now,op1+op2);
		}
		noww+=now;
		ans+=(h[i][h[i].size()-1]-1)*2;
		q.push({now,i});
	}

	while(q.size()>1){
		pir op1=q.top();
		q.pop();
		pir op2=q.top();
		noww+=(ww-1)*2-op1.first-op2.first;
		q.pop();
		ans=min(ans,noww);
	}
	printf("%lld",ans);
}

signed main(){
	// freopen("1.in","r",stdin);

	int t=1;
	while(t--) work();
	return 0;
}
//code submission time--- 5.13 --- AT_arc219_c
```

如果有哪些地方讲得不好，还请多多担待并指出，感谢阅读，谢谢喵\~\~\~

---

### 题解 2：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：qwq_miao（UID 1421829）
- 发布时间：2026-05-14 06:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zds4519o

为什么好多人没做出来啊。

# 思路

本题的移动规则为左右行走代价为 $1$，在最左与最右列上下乘坐电梯代价为 $0$。

我们需要遍历所有门并返回起点，总代价由行走距离决定。

最优路径可通过两种策略求解，取较小值。

- 不使用电梯策略：不使用电梯，每一层从起点出发遍历该层所有门后返回左侧，代价为该层最右侧门位置到起点距离的两倍。

- 电梯策略：利用电梯，每一层只需要遍历中间必要区间，其余距离通过电梯免费上下，减少行走距离。对每层可节省的距离排序后贪心选取，结合电梯切换的固定代价计算最优值。

# 推导

设 $c = w-1$。

对每一层，记最右侧门位置为 $mx$，基础代价为 $2(mx-1)$。

记该层最大间隔为 $mg$，可节省距离 $d = 2c-2mg$。

将所有 $d$ 降序排序并求前缀和 $s$。

枚举使用优化策略的层数 $j$，计算对应电梯切换次数 $t$，总代价为：

$$
sd + t\cdot c - s_j
$$

最终答案为基础策略总代价与优化策略最小代价中的较小值。

:::info[AC code]
```c++
#include <bits/stdc++.h>
#define int long long
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
using namespace std;
typedef long long ll;
typedef pair<int, int> PII;
const int N = 4e6 + 7;
const int MOD = 998244353;
const int INF = 0X3F3F3F3F;
// const int dx[] = {-1, 1, 0, 0, -1, -1, +1, +1};
// const int dy[] = {0, 0, -1, 1, -1, +1, -1, +1};
const int dx[] = {-1 , 1 , 0 , 0} ;
const int dy[] = {0 , 0 , -1 , 1} ;

inline int read ()
{
	int s = 0 , w = 1 ;
	char ch = getchar () ;
	while (ch < '0' || ch > '9')
	{
		if (ch == '-')
			w = -1;
		ch = getchar () ;
	}
	while (ch >= '0' && ch <= '9')
	{
		s = s * 10 + ch - '0' ;
		ch = getchar ();
	}
	return s * w ;
}
inline void write (int x)
{
	if (x < 0) putchar ('-') , x = -x ;
	if (x > 9) write (x / 10) ;
	putchar (x % 10 + '0') ;
	return ;
}

signed main()
{
	fst ;
    int h , w ;
    int n ;
    cin >> h >> w >> n ;
    vector<PII > p(n) ;
    for (int i = 0  ; i < n  ; i ++)
    {
        cin >> p[i].first >> p[i].second ;
    }
    sort(p.begin() , p.end()) ;
    int c = w - 1 ;
    int sa = 0 , sd = 0 ;
    vector<int> d ;
    int i = 0 ;
    while (i < n)
    {
        int r = p[i].first ;
        vector<int> v ;
        while (i < n && p[i].first == r)
        {
            v.push_back(p[i].second) ;
            i ++ ;
        }
        int mx = v.back() ;
        int a = 2 * (mx - 1) ;
        sa = sa + a ;
        int mg = max(v[0] - 1 , w - mx) ;
        for (int j = 1  ; j < v.size()  ; j ++)
        {
            mg = max(mg , v[j] - v[j - 1]) ;
        }
        int t = 2 * c - 2 * mg ;
        sd = sd + t ;
        d.push_back(t) ;
    }
    sort(d.begin() , d.end() , greater<ll>()) ;
    int k = d.size() ;
    vector<ll> s(k + 1 , 0) ;
    for (int j = 0  ; j < k  ; j ++)
    {
        s[j + 1] = s[j] + d[j] ;
    }
    int m = 1e18 ;
    for (int j = 0  ; j <= k  ; j ++)
    {
        int t ;
        if (j == 0 || j == 1)
        {
            t = 2 ;
        }
        else
        {
            if (j % 2 == 0)
            {
                t = j ;
            }
            else
            {
                t = j + 1 ;
            }
        }
        int co = sd + t * c - s[j] ;
        if (co < m)
        {
            m = co ;
        }
    }
    int ans = min(sa , m) ;
    cout << ans ;
    return 0 ;
}
```
:::

---

### 题解 3：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-14 13:41
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9ox9qgvx

简单题。

杂鱼 flc 这都写不出来，杂鱼杂鱼。

---

换行无代价，所以行号除了区分在不在同一行以外没有用处。

解决一行有哪些方式？

一个很暴力的办法是直接冲到对面的电梯，然后换行再冲回来。这样用 $2n$ 次移动解决了两行。

另一个办法不用换行，把这一行的点从某一个位置开始切开，左侧的点从左边的电梯开始折返跑解决，右侧的点同理。

我们对一行计算折返跑的最小代价，注意不要漏左侧没点以及右侧没点的情况。

有的时候穿过一整行会劣于最优的折返跑，所以我们可以从全部都选择冲刺的情况开始调整。

每次调整显然优先选择折返跑代价最小的情况，于是可以同时计算后面还需要的冲刺次数，于是就按顺序扫一遍取最小代价就好了。

注意我们折返跑有一段是后面向前的折返跑，所以至少需要冲刺两次抵达另一端的电梯。

如果一次冲刺都没有需要另外统计，这是简单的。

```cpp
map<int,vector<int>>ve;
vector<int>qwq;
inline void solve(){
    int n,m;
    cin>>n>>n>>m;
    while(m--){
        int x,y;
        cin>>x>>y;
        y--;
        ve[x].push_back(y);
    }
    n--;
    int ans=ve.size()+ve.size()%2;
    ans*=n;
    int ans2=0;
    int ans3=n*2;
    for(auto flc:ve){
        sort(flc.second.begin(),flc.second.end());
        int s=flc.second[flc.second.size()-1];
        ans2+=2*s;
        ans3+=2*(n-flc.second[0]);
        for(int i=1;i<flc.second.size();i++)
        s=min(s,flc.second[i-1]+n-flc.second[i]);
        s=min(s,n-flc.second[0]);
        s*=2;
        qwq.push_back(s);
    }
    ans=min({ans,ans2,ans3});
    sort(qwq.begin(),qwq.end());
    int sum=0;
    for(int i=0;i+1<qwq.size();i++){
        sum+=qwq[i];
        int pwp=qwq.size()-i-1;
        ans=min(ans,(int)(sum+n*(pwp+pwp%2)));
    }
    cout<<ans;
}
signed main(){
    int t=1;
    // t=read();
    while(t--)solve();
    return 0;
}
// 这座城市还活著。
// 或许比不上过去充满荣景的全盛时期，但尽管如此，这里有许多人相信著未来，并且活在当下。
```

---

### 题解 4：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2026-05-13 13:00
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kwcp976f

分两种情况讨论：一直只在最左侧的 $1$ 列移动，还是要涉及到最右侧的 $m$ 列。

先把每一行的关键点排序。

一直在最左侧的 $1$ 列移动是好做的，每一行的关键点，最右侧的那个记作 $r$，则 $\sum 2(r-1)$ 即为这种情况的答案，就是每一行过去摸一下就回来。

然后一种是两侧都能用。我们先抛开走到 $m$ 列的代价，每一行的代价是，$\min\{2(p_i-1)+2(m-p_{i+1})\}$，就是走到 $1$ 列摸一下走回去，加上走到 $m$ 列摸一下走回去。钦定 $p_0=1,p_{k+1}=m$。

现在的基础代价是 $2(m-1)+\sum \min\{2(p_i-1)+2(m-p_{i+1})\}$，因为还得走到 $m$ 列再走回来。

但是走到 $m$ 列再走回来，这个无形之中就可以再消掉两行的代价！我们找到 $\min\{2(p_i-1)+2(m-p_{i+1})\}$ 很大的一行，可以选择在这一行从 $1$ 走到 $m$，这样就抵掉了这一行的。同理，最后走回来的时候也可以抵掉一行的代价。

总之我们每次可以这样操作：基础代价为 $\sum \min\{2(p_i-1)+2(m-p_{i+1})\}$，加上 $2(m-1)$，然后选不超过两行，把它们的代价扣掉。

用一个大根堆维护每一行的 $\min\{2(p_i-1)+2(m-p_{i+1})\}$ 即可。为了方便实现还可以提前往里面加一个 $0$ 防止最后只选一行的情况没写明白。

<https://atcoder.jp/contests/arc219/submissions/75702894>

---

### 题解 5：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：Shellchen（UID 935896）
- 发布时间：2026-05-14 17:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fho8ytvj

注意到，遍历一行的所有门，有这么几种方法：

- 事先到达左侧，然后走到最右的门，然后返回。
- 事先到达右侧，然后走到最左的门，然后返回。
- 选择任何一扇门，用类似上面的方法从左边穿过这扇门左边的门，从右边穿过这扇门右边的门。
- 直接从左穿到右，或者从右穿到左（下文称为“穿场”，别问我为什么因为我想题的时候用的是这个词）。

首先特判掉没有穿场的情况，也就是说全是第一种。这个的实现是简单的。

之后首先将门用行第一关键字，列第二关键字排序，之后就可以用类似离散化的方式将行编号设为 $1$ 至 $k$，其中 $k$ 是出现的不同行数。

然后考虑 dp。设：

- $dp_{i,0}$ 表示考虑到第 $i$ 行，且没穿场过的情况。（这里的 $i$ 是上面重新编号后的编号，下同。）
- $dp_{i,1}$ 表示考虑到第 $i$ 行，且穿场次数为奇数的情况。
- $dp_{i,2}$ 表示考虑到第 $i$ 行，且穿场次数为正偶数的情况。

之后，前两种情况的转移是容易的，直接找到左 / 右端点后从对应状态转移即可。注意：这些转移与穿场次数无关，**也就是说即使你穿场了奇数次，也可以从左边穿过所有门**，右边同理。

第三种情况枚举断点后计算左右侧的贡献之和即可。

第四种情况的话，贡献永远是左侧至右侧的距离，从**奇偶性相反**的状态转移即可。具体地，$dp_{i,1}$ 从 $dp_{i,0}$ 与 $dp_{i,2}$ 转移，$dp_{i,2}$ 从 $dp_{i,1}$ 转移，$dp_{i,0}$ 不能从这种情况转移（因为表示没穿过场）。

最终答案即为 $dp_{k,2}$。注意与从未穿场的情况取 $\min$。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define lowbit(x) ((x)&(-(x)))
const int N=5e5+10,mod=998244353;
pair<int,int>a[N];
int dp[N][3];
signed main()
{
	memset(dp,0x3f,sizeof(dp));
	dp[0][0]=0;
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int h,w,n;
	cin>>h>>w>>n;
	for(int i=1;i<=n;i++) cin>>a[i].fi>>a[i].se;
	sort(a+1,a+n+1);
	int cl=0;
	int j=0;
	for(int i=1;i<=n;)
	{
		int t=a[i].fi,fl=a[i].se,fr=a[i].se;
		int ti=i;
		while(i<n&&a[i+1].fi==t)
		{
			i++;
			fl=min(fl,a[i].se);
			fr=max(fr,a[i].se);
		}
		j++;
		for(int k=ti;k<i;k++)
		{
			dp[j][0]=min({dp[j][0],dp[j-1][0]+(a[k].se-1)*2+(w-a[k+1].se)*2});
			dp[j][1]=min({dp[j][1],dp[j-1][1]+(a[k].se-1)*2+(w-a[k+1].se)*2});
			dp[j][2]=min({dp[j][2],dp[j-1][2]+(a[k].se-1)*2+(w-a[k+1].se)*2});
		}
		cl+=(fr-1)*2;
		dp[j][0]=min({dp[j][0],dp[j-1][0]+(fr-1)*2,dp[j-1][0]+(w-fl)*2});
		dp[j][1]=min({dp[j][1],dp[j-1][1]+(fr-1)*2,dp[j-1][1]+(w-fl)*2,dp[j-1][0]+w-1,dp[j-1][2]+w-1});
		dp[j][2]=min({dp[j][2],dp[j-1][2]+(fr-1)*2,dp[j-1][2]+(w-fl)*2,dp[j-1][1]+w-1});
		i++;
	}
	cout<<min(dp[j][2],cl);
	return 0;
}
```
:::

---

### 题解 6：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-05-13 20:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t4on9h8d

赛时分类讨论分错死活不对，赛后补题光速过题，还好 unr 不然掉分了。

由于坐电梯没有花费，我们可以任意安排访问某行的顺序。

对于每一行而言，我们有三种方式把这一行所有门都访问一遍：

- 从第 $1$ 列开始一路走到底走到第 $W$ 列，或者从第 $W$ 列开始一路走到底走到第 $1$ 列。
- 从第 $1$ 列开始，走到离第 $1$ 列最远的门然后折返回到第 $1$ 列。
- 从第 $1$ 列开始，走到某个门然后回头，等下一次某个时间走到第 $W$ 列之后，把剩下没走的门全部走一遍，然后回到第 $W$ 列。

我们注意到这样一件事情：只要我们在某一行进行了第一种访问方式，我们就可以在其它任意行使用第三种访问方式。

因此我们可以对于是否使用第一种访问方式分类讨论。

- 如果我们不使用，那么我们对于每一行都得使用第二种访问方式。
- 反之我们设 $f_{i,0}$ 为考虑前 $i$ 行，前 $i$ 行没有进行过第一次操作的最小代价，$f_{i,1}$ 为考虑前 $i$ 行，前 $i$ 行进行过奇数次第一次操作的最小代价，$f_{i,2}$ 为考虑前 $i$ 行，前 $i$ 行进行过偶数次第一次操作的最小代价。转移的时候对于每一行枚举一个断点，取代价最小的断点即可。

需要对所有点离散化并排序，时间复杂度 $O(N \log N)$。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 3e+5 + 5, inf = 1e17;
int n, NOI, IOI, m;
int b[maxn], f[maxn][3];
vector<int> v[maxn];
struct V {
    int x, y;
}a[maxn];
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> NOI >> IOI;
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i].x >> a[i].y;
        b[++m] = a[i].x;
    }
    sort(b + 1, b + m + 1);
    m = unique(b + 1, b + m + 1) - b - 1;
    for (int i = 1; i <= n; i++) {
        a[i].x = lower_bound(b + 1, b + m + 1, a[i].x) - b;
        v[a[i].x].push_back(a[i].y);
    }
    f[0][1] = f[0][2] = inf;
    int CZR = 0;
    for (int i = 1; i <= m; i++) {
        sort(v[i].begin(), v[i].end());
        int res = min(v[i].back() - 1, IOI - v[i][0]);
        int o = v[i].back() - 1;
        for (int j = 1; j < (int)v[i].size(); j++) {
            res = min(res, v[i][j - 1] - 1 - v[i][j] + IOI);
        }
        res *= 2;
        o *= 2;
        CZR += o;
        f[i][0] = f[i - 1][0] + res;
        f[i][1] = min(min(f[i - 1][0], f[i - 1][2]) + IOI - 1, f[i - 1][1] + res);
        f[i][2] = min(f[i - 1][2] + res, f[i - 1][1] + IOI - 1);
    }
    cout << min({CZR, f[m][2], f[m][1] + IOI - 1});
    return 0;
}
```

:::

---

### 题解 7：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：zhou_jh（UID 1112650）
- 发布时间：2026-11-03 21:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ul089ird

# AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator) 题解

## 题意概述

给你一个 $n \times m$ 的网格，开始你位于 $(1, 1)$，这个网格上有 $w$ 个点，每个点用 $(a_i, b_i)$ 表示。你可以做横向移动，即向左向右移动，花费 $1$，当前如果你位于 $1$ 列或 $m$ 列你可以上下移动，花费 $0$，现在你想访问每一个点至少一次，并最后返回 $(1, 1)$。问最小花费。

## 题目分析

显然两种情况啊。

1. 我不去第 $m$ 列，直接在第一列上下移动，把所有要去的点去一趟，最后返回。

2. 我去第 $m$ 列几趟，我先在第 $1$ 列上下移动去一些点，再过去，去一些点再回来，去一些点....，最后回到 $(1, 1)$。

第一种情况很好说啊，对于每一个有点的行，我们设第 $i$ 行的一个点 $j$ 为 $p_{i, j}$，$s_i$ 为这一行的点的个数，令 $mx_i = \max_{j = 1}^{s_i} p_{i, j}$，那么第一种情况的答案就是 $$\sum 2 \times (mx_i - 1)$$

第二种情况想一下，显然我要去 $2$ 的倍数趟才能再回来，既然我们决定过去了，那对于每一行，我们就可以再靠近第 $1$ 列的一侧吃一些点，再在 $m$ 那一侧时，吃掉剩下靠近 $m$ 的点，所有对于每一行，我们求一个 $f_i$ 表示该行靠近 $1$ 吃掉一些点，再靠近 $m$ 吃掉一些点的最小花费，怎么求这个 $f_i$。我们还是用上面那个 $p_{i,j}$，我们对每个 $p_i$ 排序，那每一行的 $$f_i = 2 \times (m - 1) - 2 \times (p_{i, j + 1} - p_{i, j})$$

既然我们要在 $1$ 列和 $m$ 列都吃一些点，那么我们要过到 $m$ 那一列去，然而每一个 $f_i$ 又是有大有小的，我们贪心的想，要横穿一行，我们肯定不横穿空行，我们肯定选择 $f_i$ 大的行横穿，那么我们把 $f$ 从大到小排个序，然后扫一遍 $f$，每一次考虑把两行改为横穿的贡献，最后取 min 即可。（这边我比较懒，直接全枚举的。如果不懒的话，可以算到答案不减反增的地方停止循环）我们令 $sum_i$ 表示 $\sum_{j = 1}^{i}f_j$，则我们每次改 $i(i \bmod 2 = 0)$ 行的贡献就是 $sum_{sizeof{f}} - sum_i + i \times (m - 1)$。

## 实现流程

1. 读入，注意到 $n, m$ 比较大，但是点的个数 $w$ 比较小，我们考虑对有点的行离散化，也就是对 $a$ 离散化。

2. 离散化以后，枚举每一个离散过后有点的行 $p_i$，先求解情况一的答案，然后对该行的点排序（这里记得再给每一行插两个哨兵 $1$，$m$），求出最小的 $f_i$。

3. 最后对 $f$ 排序，对离散化后的行数枚举 $2$ 的倍数 $i$，考虑把排序后前 $i$ 行的贡献改成横穿的贡献，取最小值为第二种情况的答案。

4. 最后答案就是情况一的答案和情况二的答案的最小值。

## 参考代码

```cpp
#include<iostream>
#include<cstdio>
#include<cmath>
#include<algorithm>
#include<vector>
#include<string>
#include<bitset>
#include<queue>
#include<set>
#include<map>
#include<unordered_map>
#include<ctime>
#include<random>
#define int long long
#define SyncStream

using namespace std;

bool START;
const int N = 1e6 + 10;
const int M = 100;
const int mod = 1e9 + 7;
const double eps = 1e-9;
typedef long long LL;
typedef unsigned long long ULL;
typedef double db;
typedef pair<int, int> PII;

int read(){
    int x = 0, f = 1; char ch = getchar();
    while(!isdigit(ch)){if(ch == '-') f = -f; ch = getchar();}
    while(isdigit(ch)){x = (x << 1) + (x << 3) + ch - '0'; ch = getchar();}
    return x * f;
}

void write(int x){
    if(x < 0) putchar('-'), x = -x;
    if(x > 9) write(x / 10);
    putchar(x % 10 + '0');
}

int a[N], b[N];
vector<int> p[N];

vector<int> v;
int find(int x){
    return lower_bound(v.begin(), v.end(), x) - v.begin(); 
}

int f[N];
int sum[N];

bool END;
signed main(){

#ifndef ONLINE_JUDGE
    freopen("data.in", "r", stdin);
    freopen("data.out", "w", stdout);
#endif

#ifdef SyncStream
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
#endif

    int n, m;
    cin>>n>>m;

    int q;
    cin>>q;

    for(int i = 1 ; i <= q ; i ++) cin>>a[i]>>b[i], v.push_back(a[i]);

    v.push_back(-0x3f3f3f3f3f3f3f3f);
    sort(v.begin(), v.end());
    v.erase(unique(v.begin(), v.end()), v.end());
    int s = v.size() - 1;

    for(int i = 1 ; i <= q ; i ++){
        int x = find(a[i]);
        p[x].push_back(b[i]);
    }

    int ans1 = 0;
    for(int i = 1 ; i <= s ; i ++){
        int mx = 0;
        for(int j = 0 ; j < p[i].size() ; j ++){
            mx = max(mx, p[i][j]);
        }
        ans1 += 2 * (mx - 1);

        p[i].push_back(1), p[i].push_back(m);
        sort(p[i].begin(), p[i].end());
        f[i] = 2 * (m - 1);
        for(int j = 0 ; j < p[i].size() - 1 ; j ++){
            f[i] = min(f[i], 2 * (m - 1) - 2 * (p[i][j + 1] - p[i][j]));
        }
    }

    sort(f + 1, f + s + 1);
    reverse(f + 1, f + s + 1);

    for(int i = 1 ; i <= s ; i ++){
        sum[i] = sum[i - 1] + f[i];
    }

    int ans2 = 0x3f3f3f3f3f3f3f3f;
    for(int i = 2 ; i <= s ; i += 2){
        ans2 = min(ans2, sum[s] - sum[i] + i * (m - 1));
    }

    cout<<min(ans1, ans2)<<'\n';

    cerr<<"Time : "<<clock() / CLOCKS_PER_SEC<<"s\n";
    cerr<<"Memory : "<<(db)abs(&END - &START) / 1024.0 / 1024.0<<"MB\n";
    return 0;
}
```

---

### 题解 8：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator) 题解

- 作者：linjunye（UID 745970）
- 发布时间：2026-05-24 13:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fnrc7uly

一种别样的分讨做法。

首先行与行是独立的，所以每行无非四种状态：左边进左边出，右边进右边出，跨过整行，左边进左边出再右边进右边出。

定义下界为：四种情况代价的最小值。

开始分讨：

#### 所有行都可以让“左边进左边出”最优

此时显然取到下界。

#### 使“跨过整行”最优个数可以为偶数

此时显然取到下界。

#### 所有行“跨过整行”都是不优的

考虑两行换成“跨过整行”。记录这样的变化量，排序之后选最小和次小即可。

#### 使“跨过整行”最优个数只能为奇数

如果这些行都是“跑整行”最优，而其它三种策略严格不优。分类讨论：

- 如果占满了整个格子：答案显然。

- 其它情况：可以考虑减去一个或者增加一个“跨过整行”。

否则有两种情况：要么减去一个“跨过整行”，要么增加一个“跨过整行”。

不难得出直接增加一个“跨过整行”的行是不劣的。选最小变化量即可。

一个 corner case：我可以全部“左边进左边出”，把我们分讨后的答案和这个取最小值即可。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
mt19937 rnd(chrono::system_clock::now().time_since_epoch().count());
constexpr int N=1000010;
constexpr int mod=1e9+7;
constexpr int INF=0x3f3f3f3f3f3f3f3f;
constexpr int dx[]={-1,0,1,0};
constexpr int dy[]={0,-1,0,1};
int H,W;
int n;
int x[N],y[N];
int mx[N],mn[N];
int zt[N];//状态
int val[N][4];
vector<int>d[N];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>H>>W;
    cin>>n;
    for(int i=1;i<=n;i++)cin>>x[i]>>y[i];
    n++;x[n]=1,y[n]=1;
    vector<int>v;
    for(int i=1;i<=n;i++)v.push_back(x[i]);
    sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());
    for(int i=1;i<=n;i++)x[i]=lower_bound(v.begin(),v.end(),x[i])-v.begin();
    H=(int)v.size();
    for(int i=0;i<H;i++)mx[i]=0,mn[i]=INF,val[i][3]=INF;
    for(int i=1;i<=n;i++){
        d[x[i]].push_back(y[i]);
    }
    for(int i=0;i<H;i++){
        sort(d[i].begin(),d[i].end());
        for(int j=0;j<(int)d[i].size()-1;j++)val[i][3]=min(val[i][3],2*(W-1)-2*(d[i][j+1]-d[i][j]));
    }
    for(int i=1;i<=n;i++){
        mx[x[i]]=max(mx[x[i]],y[i]);
        mn[x[i]]=min(mn[x[i]],y[i]);
    }
    for(int i=0;i<H;i++){
        int LL=2*(mx[i]-1);
        int RR=2*(W-mn[i]);
        int LR=W-1;
        int LLRR=val[i][3];
        val[i][0]=LL,val[i][1]=RR,val[i][2]=LR;
        int minval=min({LL,RR,LR,LLRR});
        if(LR==minval)zt[i]|=1;
        if(RR==minval)zt[i]|=2;
        if(LL==minval)zt[i]|=4;
        if(LLRR==minval)zt[i]|=8;
    }
    vector<int>cnt(16,0);
    for(int i=0;i<H;i++)cnt[zt[i]]++;
    if(H==1){
        cout<<2*(mx[0]-1)<<"\n";
        return 0;
    }
    int cntLL=0;
    for(int i=0;i<H;i++)cntLL+=((zt[i]&4)!=0);
    if(cntLL==H){//全部可以左，取到下界
        int ans=0;
        for(int i=0;i<H;i++)ans+=min({val[i][0],val[i][1],val[i][2],val[i][3]});
        cout<<ans<<"\n";
        return 0;
    }
    int cntLR=0;
    for(int i=0;i<H;i++)cntLR+=((zt[i]&1)!=0);
    if((cnt[1]>=2&&cnt[1]%2==0)||(cntLR-cnt[1]&&cnt[1])||cntLR-cnt[1]>=2){//取到下界
        int ans=0;
        for(int i=0;i<H;i++)ans+=min({val[i][0],val[i][1],val[i][2],val[i][3]});
        cout<<ans<<"\n";
        return 0;
    }
    //一种可能：把所有RR改成LL
    int anss=0;
    for(int i=0;i<H;i++)anss+=val[i][0];
    if(cntLR==0){//没有值，total+最小 delta min+次小 delta min
        int ans=0;
        for(int i=0;i<H;i++)ans+=min({val[i][0],val[i][1],val[i][2],val[i][3]});
        vector<int>vv;
        for(int i=0;i<H;i++){
            vv.push_back(val[i][2]-min({val[i][0],val[i][1],val[i][3]}));
        }
        sort(vv.begin(),vv.end());
        assert(vv.size()>1);
        cout<<min(anss,ans+vv[0]+vv[1])<<"\n";
        return 0;
    }
    //奇数，total+除了跑整行之外的delta min
    if(cntLR-cnt[1]==0){//整行的为奇数，多跑一个
        if(cnt[1]==H){
            cout<<(H+1)*(W-1)<<"\n";
            return 0;
        }
        int ans=0;
        for(int i=0;i<H;i++)ans+=min({val[i][0],val[i][1],val[i][2],val[i][3]});
        vector<int>vv;
        for(int i=0;i<H;i++){
            if(zt[i]==1)continue;
            vv.push_back(val[i][2]-min({val[i][0],val[i][1],val[i][3]}));
        }
        assert(vv.size());
        sort(vv.begin(),vv.end());
        if(cnt[1]>1){//还可以考虑去掉一个LR
            int mn=INF;
            for(int i=0;i<H;i++){
                if(zt[i]==1){
                    mn=min(mn,-val[i][2]+min({val[i][0],val[i][1],val[i][3]}));
                }
            }
            cout<<min({anss,ans+vv[0],ans+mn})<<"\n";
            return 0;
        }
        cout<<min({anss,ans+vv[0]})<<"\n";
        return 0;
    }
    //不选：tot最小+delta min+次小 delta min
    //然而，最小delta min=0
    //所以不如选了，选最小delta min
    int ans=0;
    for(int i=0;i<H;i++)ans+=min({val[i][0],val[i][1],val[i][2],val[i][3]});
    vector<int>vv;
    for(int i=0;i<H;i++){
        if(zt[i]&1)continue;
        vv.push_back(val[i][2]-min({val[i][0],val[i][1],val[i][3]}));
    }
    assert(vv.size());
    sort(vv.begin(),vv.end());
    cout<<min(anss,ans+vv[0])<<"\n";
    return 0;
}
```

---

### 题解 9：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：yinpeichu2021（UID 557463）
- 发布时间：2026-05-19 17:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x7ljcr10

我们定义题目中的“门”为关键点。

首先有一种方案是，只在第一列上下走动，这个答案是容易求出的，只需要求出每一行最靠右的关键点的列坐标就可以了。令各行最靠右的列坐标分别为 $mx_i$，那么答案就是 $\sum2(mx_i-1)$。接下来就考虑会在最后一列上下走动的答案。

我们先不考虑在两列之间往返产生的影响。对于某一行，就会选择距离最远的两相邻关键点（特别地，这些点需要包括第一列和最后一列上的点），然后他们之间的间隔不走，其余的间隔都会往返。即：令关键点纵坐标从小到大排序后分别为 $p_{1\sim k}$，那么这一行产生的代价最小就是 $a_t=\min\limits_{1\le i<k}2(w-p_{i+1}+p_i-1)$。这个的计算过程是 $\sum k=\mathcal O(n)$ 的。

接下来考虑在两列之间往返。我们发现，某一行的代价 $a_t$ 可以被 $w-1$ 代替（即作为“桥梁”连接第一列和最后一列），但是 $w-1$ 的数量必须得是偶数。如果此时 $w-1$ 的数量是奇数，但是每一行都变成了“桥梁”，那么就需要从某一个“桥梁”回去，多出 $w-1$ 的代价。

接下来将所有的 $a_t$ 从大到小排序（设排序后数组为 $b_{1\sim m}$），然后两两分组进行贪心即可。注意游离的单点，并且需要至少一次往返。具体实现见代码。时间复杂度为 $\mathcal O(n\log n)$。

:::info[本题代码]

```cpp
#include<bits/stdc++.h>
#define eps 1e-6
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
#define MOD 998244353
#define MAXN 300005
int h,w,n;
struct node{int x,y;}a[MAXN];
bool cmp(node a,node b){return a.x==b.x?a.y<b.y:a.x<b.x;}
map<int,int>mx;
map<int,vector<int> >mp;
signed main(){
	cin>>h>>w>>n;
	for(int i=1;i<=n;i++)cin>>a[i].x>>a[i].y;
	sort(a+1,a+n+1,cmp);
	for(int i=1;i<=n;i++){
		mx[a[i].x]=max(mx[a[i].x],a[i].y);
		mp[a[i].x].push_back(a[i].y);
	}
	// 第一种方案
	LL S1=0,ans1;
	for(auto[r,v]:mx)S1+=2*(v-1);
	ans1=S1;
	// 第二种方案
	LL S2=2*(w-1),ans2;
	multiset<LL>Se;
	for(auto[r,v]:mx){
		int s=INT_MAX,las=1;
		mp[r].push_back(w);
		for(int x:mp[r])
			s=min(s,2*((w-1)-(x-las))),las=x;
		S2+=s,Se.insert(s);// 题解中的 a_t 等于此处的 s
	}
	ans2=S2;
	bool fl=0;
	// 贪心过程用 multiset 实现
	for(auto it=--Se.end();;){
		if(it==Se.begin()){
			if(!fl)ans2-=*it,fl=1;
			// 第一次就成为单点
			break;
		}else{
			if(!fl)// 第一次往返
				fl=1,ans2+=-(*it+*prev(it));
			else if(*it+*prev(it)>=2*(w-1))
				ans2+=2*(w-1)-(*it+*prev(it));
				// 两两分组进行贪心
			else break;// 否则一定不优
		}
		it--;
		if(it==Se.begin())break;
		it--;
	}
	cout<<min(ans1,ans2);
	
	return 0;
}
```

:::

---

### 题解 10：题解：AT_arc219_c [ARC219C] Traveling Door-to-Door Salesman (Elevator)

- 作者：David_H_（UID 238981）
- 发布时间：2026-05-17 11:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ejog7e2o

对实现苦手太不友好了。

## 题意

给你一个 $h\times w$ 网格。两侧上下代价为 0，中间左右走单位长度代价为 1，求走遍所有给定点所需最小代价。

$1\leq h\leq 10^9, 1\leq w\leq 10^9$。点的个数 $n\leq 3\times 10^5$

## 思路

考虑对每一行，我们可以进行如下三种决策：
 1. 从左边走到最右边的点然后折返（只用左侧）；
 2. 左侧走一点，右侧走剩下的（两侧都用）。
 3. 走完一整行；


显然如果存在只用右侧的情况，那我归到两侧都用里面去即可。

因为行号不重要，我们把每一行的拎出来单独去决策。

我们要么选方案 1，要么选方案 2。我们思考如果我们全都选择两者最小值的话，那么必然有偶数次穿梭。这意味着我们直接统计把每一行最小值变成穿梭的代价（有可能代价变多，有可能代价变小），然后最后加和就可以了。此外还有一种可能就是完全不穿梭，我们额外统计一个这个变量就好了。

这是容易实现的，最后进行一个排序，总的时间复杂度就是 $O(n\log n)$。

## Code

```cpp
#include <bits/stdc++.h>

#define all(x) begin(x), end(x)
#define sz(x) (int) (x).size()

using namespace std;

using i64 = long long;
using u64 = unsigned long long;
using i128 = __int128_t;
using u128 = __uint128_t;
using pii = std::pair<int, int>;
using vi = vector<int>;

int main() {
    cin.tie(nullptr)->sync_with_stdio(false);
    int h, w, n;
    cin >> h >> w >> n;
    map<int, vector<int>> mp;
    for (int i = 0; i < n; i++) {
        int r, c;
        cin >> r >> c;
        mp[r].push_back(c);
    }
    i64 ans1 = 0, ans2 = 0;
    int cnt = 0;
    vector<i64> l1, l2;
    for (auto &[_, v] : mp) {
        sort(all(v));
        i64 l = 2ll * (v.back() - 1);
        i64 r = 2ll * (w - v.front());
        i64 tmp = 2e18;
        for (int i = 0; i < sz(v) - 1; i++) {
            tmp = min(tmp, 2ll * (v[i] - 1) + 2ll * (w - v[i + 1]));
        }
        ans1 += l;
        i64 cur = min({l, r, tmp});
        if (w - 1 < cur) {
            cnt++;
            ans2 += w - 1;
            l1.push_back(cur - w + 1);
        } else {
            ans2 += cur;
            l2.push_back(w - 1 - cur);
        }
    }
    l2.push_back(w - 1);
    l2.push_back(w - 1);
    sort(l1.begin(), l1.end());
    sort(l2.begin(), l2.end());
    if (cnt % 2 != 0) {
        if (cnt == 1) {
            ans2 += l2[0];
        } else {
            ans2 += min(l2[0], l1[0]);
        }
    } else {
        if (cnt == 0) {
            ans2 += l2[0] + l2[1];
        }
    }
    cout << min(ans1, ans2) << '\n';
    return 0;
}
```

---

### 题解 11：ARC-- 219C 题解

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-05-15 17:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uoz6pk6h

:::align{right}

网格如阡陌铺展，步履丈量左右寸程，电梯纵贯层叠楼宇。

推销员以智慧为尺，踏遍千门，循最小代价轻身归返。

每一步皆是精打细算，每一程都化繁为简，归途如风，无痕而至。

——豆包

:::

---

在行之间的移动代价是 $0$，因此实际上行号只是区分哪些门在一行。

显然地，如果我们要进行从 $1$ 到 $W$ 的操作 $X$ 次，那么我们也必须进行从 $W$ 到 $1$ 的操作恰好 $X$ 次。注意到这种操作的代价是固定的，为 $(W-1)$。

因为 $X$ 可以为零，不妨分两种情况讨论。

::::info[情况一：不使用在 $W$ 列的电梯]{open}
记每一行最右侧的门的列号为 $K$，则答案为所有 $2 \times (K-1)$ 的和。
::::

::::info[情况二：要使用在 $W$ 列的电梯]{open}
在这种情况下，每一行的 $1$ 和 $W$ 均可到达，因此我们需要找到每行的最小代价。显然这可以通过 $O(N)$ 的时间完成。具体过程可以参考代码。

然后可以使用大根堆维护这个代价。因为从 $1$ 到 $W$ 的操作加上从 $W$ 到 $1$ 的操作代价是偶数，所以每次取出堆顶的两个元素，记为 $x$ 和 $y$，则如果 $x + y > 2 \times (W-1)$，那这时可以将这两行的代价降低。为避免堆空的情况，可以预先塞入若干个 $0$，因为可以在空行进行移动操作。这个思想参照@[沉石鱼惊旋](luogu://user/516346)的[题解](https://www.luogu.com.cn/article/kwcp976f)。
::::

[记录](https://atcoder.jp/contests/arc219/submissions/75775146)。

---

