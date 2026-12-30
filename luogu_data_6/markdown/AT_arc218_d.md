# AT_arc218_d [ARC218D] I like Increasing

- 难度：省选/NOI−（difficulty=6）
- 标签：贪心, 倍增, 二分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc218_d

## 题目描述

给定一个长度为 $N$ 的排列 $P = (P_1, P_2, \dots, P_N)$，其元素为 $1,2,\dots,N$ 的一个排列。

对于一个整数序列 $x=(x_1,x_2,\dots,x_k)$，定义该序列的 **得分** 为满足 $x_i < x_{i+1}$ 的下标 $i$ 的个数。

需要处理 $Q$ 次如下的查询：

- 给定正整数 $l$ 和 $r$，满足 $1 \le l \le r \le N$，对于 $X = (P_l,P_{l+1},\dots,P_r)$，解决下列问题：
    - 设 $M$ 表示 $X$ 的所有非空子序列得分的最大值。求得分等于 $M$ 的所有非空子序列中，长度的最小值。

**子序列**的定义如下：对于一个序列 $A$，其子序列是通过从 $A$ 中去除零个或多个元素，并保持剩余元素的相对顺序得到的序列。

## 输入格式

输入从标准输入读取，格式如下：

> $N$   $Q$
> $P_1\ P_2\ \dots\ P_N$
> $\mathrm{query}_1$
> $\mathrm{query}_2$
> $\vdots$
> $\mathrm{query}_Q$

每个查询格式如下：

> $l\ r$

## 输出格式

输出 $Q$ 行，第 $i$ 行输出对应 $\mathrm{query}_i$ 的答案。

## 样例

### 样例输入 #1

```text
6 4
2 1 4 6 3 5
1 3
3 6
2 2
1 6
```

### 样例输出 #1

```text
2
4
1
5
```

### 样例输入 #2

```text
12 8
8 3 5 7 9 6 11 1 10 4 12 2
3 4
10 11
5 8
3 8
4 10
2 10
5 7
1 8
```

### 样例输出 #2

```text
2
2
2
4
5
7
2
5
```

## 提示

### 样例解释 1

对于第一组查询，$X = (2,1,4)$。最大得分 $M = 1$，能得到 $M$ 的子序列有 $(2,4),(1,4),(2,1,4)$。其中最小长度为 $2$，即 $(2,4)$ 或 $(1,4)$。

对于第二组查询，$X = (4,6,3,5)$，有 $M = 2$。$(4,6,3,5)$ 的子序列 $X$ 自身的得分为 $2$，长度为 $4$，这是得分为 $2$ 的最短子序列。

对于第三组查询，$X = (1)$，$M = 0$。子序列 $(1)$ 得分为 $0$，长度为 $1$。

对于第四组查询，$X = (2,1,4,6,3,5)$，有 $M = 3$，子序列 $(2,4,6,3,5)$ 得分为 $3$，长度为 $5$。

### 数据范围

- $1 \le N, Q \le 2 \times 10^5$
- $P$ 是 $1,2,\dots,N$ 的一个排列。
- $1 \le l \le r \le N$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc218_d [ARC218D] I like Increasing

- 作者：dyc2022（UID 504093）
- 发布时间：2026-05-04 21:30
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/blwoxwhk

[更好的阅读体验](https://www.cnblogs.com/dyc2022/p/19972768)
***
我们称序列 $p$ 上的一组 $(i, i+1)$ 满足 $p_i < p_{i+1}$，为一个**上升位**。题目要求的就是，使**上升位**数量最大的前提下，最短的子序列长度。

先不考虑区间查询。首先我们要考虑的是，给你一个排列 $a$，怎么求出它的一个子序列，使得上升位数量最大。

我们可以先得到答案上界：我们将序列 $a$ 分成若干个极长的下降段，如 $(4, 1, 5, 3, 7, 6, 2)$ 我们分成 $(4, 1) , (5, 3), (7, 6, 2)$。假设分成了 $k$ 段，那么答案上界应该是 $k-1$。

这个为什么是上界很好理解：由于每一段递减，因此每一段内部不可能产生上升位；而相邻两个段至多产生一个上升位。因此总的上升位数量不会超过段数 $-1$。取到这个上界的条件也就是，每段至少选 $1$ 个，相邻段会产生上升位。

接下来考虑一个基于构造的证明，可以在证明答案能取到 $k-1$ 的同时，求解出最短的子序列长度。

- 对于第一段，显然选的数越小，后面的段越容易满足条件。因此我们选第一段的最小值。
- 假设我们前一个选的数字是 $x$，所属段是 $i$。那么
   - 如果 $x>$ 第 $i+1$ 段的最大值，那么我们在第 $i+1$ 段无论选什么数都无法和第 $i$ 段产生上升位，那就取不到上界了。因此需要在第 $i$ 段多选一个数字来满足 $i$ 和 $i+1$ 段产生上升位。由于在当前段选小的数字是不劣的，我们选择当前第 $i$ 段的最小值。容易证明当前段的最小值一定小于下一段的最大值，否则这两段应当合并称一个大段。
   - 如果 $x<$ 第 $i+1$ 段的最大值，那么一定可以通过在下一段选取合适的数字满足产生上升段的条件。由于在下一段选择尽可能小的数字更容易满足以后更多段的要求，因此我们选择 $i+1$ 段中，最小的 $>x$ 的数字。
- 当最后一个段有数字被选中的时候，答案被求得。

上述过程可以理解成，我们当前所选的数字在序列上跳的过程；而 $x$ 会跳到哪里只和初始序列和 $x$ 本身有关！

所以我们对于每个 $x$ 预处理出 $x$ 跳一步之后会跳到哪里。这个可以倍增优化。具体地，对于每次询问 $[l, r]$，如果 $l, r$ 同属一段就输出 $1$；否则就从 $l$ 所在段最小值开始跳，直到跳到 $r$ 所属段为止即可。

复杂度 $O(n \log n)$。

```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define N 200006
using namespace std;
int n,q,c,a[N],bel[N],pos[20][N];
pair<int,int> b[N];
main()
{
    scanf("%d%d",&n,&q);
    for(int i=1;i<=n;i++)scanf("%d",&a[i]);
    for(int i=1,j;i<=n;i=j+1)
    {
        for(j=i;j<n&&a[j]>a[j+1];j++);
        b[++c]={i,j};
        for(int k=i;k<=j;k++)bel[k]=c;
    }
    bel[n+1]=c+1;
    for(int j=0;j<20;j++)
        for(int i=1;i<=n+1;i++)pos[j][i]=n+1;
    for(int i=1;i<=n;i++)
    {
        if(bel[i]==c)continue;
        if(a[i]>a[b[bel[i]+1].first])pos[0][i]=b[bel[i]].second;
        else {
            int l=b[bel[i]+1].first;
            int r=b[bel[i]+1].second;
            while(l<=r)
            {
                int mid=l+r>>1;
                if(a[mid]>a[i])pos[0][i]=mid,l=mid+1;
                else r=mid-1;
            }
        }
    }
    for(int i=1;i<20;i++)
        for(int j=1;j<=n;j++)pos[i][j]=pos[i-1][pos[i-1][j]];
    while(q--)
    {
        int l,r; scanf("%d%d",&l,&r);
        if(bel[l]==bel[r]) {printf("1\n"); continue;}
        int ans=1,st=b[bel[l]].second;
        for(int i=19;~i;i--)
            if(bel[pos[i][st]]<bel[r])ans+=1<<i,st=pos[i][st];
        printf("%d\n",ans+1);
    }
    return 0;
}
```

---

### 题解 2：题解：AT_arc218_d [ARC218D] I like Increasing

- 作者：___Dice___（UID 675888）
- 发布时间：2026-05-04 12:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jmvcony4

先看看 $M$ 的是什么，观察几组数据可以发现 $M$ 其实就是原序列原封不动得到的。因为对于任意两个位置 $i,j$，满足 $p_i<p_j$，$i$ 与 $j$ 之间的数字全都没加上，可以发现把所有的 $i<k<j$ 的 $k$ 全加上是不劣的（虽然子序列长度可能变大，但是这里只考虑 $M$ 最大），因为如果 $p_k$ 小于 $p_i$（这会对 $M$ 上升提供一个贡献），大于 $p_j$ 也会产生 $1$ 点贡献。可以发现 $p_k$ 至少满足其一。接着可以归纳的证明对于其他的 $k'$ 加入也是不劣的。

知道 $M$ 的值以后，我们观察一下所有满足 $p_i<p_{i+1}$ 的那些 $i$，他们是 $i_1,i_2,\dots,i_M$，如果在每个 $i$ 和 $i+1$ 处设置断点，序列将会被分为 $M+1$ 段连续的序列。并且每段序列内部单调递减。

因为每段内部单调递减，所以上升点对肯定不可能在一段内部产生，只能在两端中各选一点产生。进一步的，发现只能在相邻两端之间产生。因为如果跳了某一段，那肯定就构不成 $M$ 个上升点对了，也就无法达到最大值。

有了这个性质之后，本题就非常简单了。对于一个位置 $p_i$，假设他下一段的最大值为 $p_x$，他本段的最小值为 $p_r$，他只有两种情况，且他的下一个位置是固定的：

1. $p_i>x$，那说明 $p_i$ 太大了，无法到下一段，只能借助这一段的最小值 $p_r$，也就是 $i$ 的下一个位置一定是 $r$。
2. $p_i<x$，那 $i$ 一定不会在自己这段跳（因为这样很浪费，不如先跳到下一段，如果有需要的话直接在下一段调到最小值就行，容易发现这一定不劣。）。也就是说 $i$ 跳到的位置 $k$ 是下一段中 $p_k$ 最小的 $p_k>i$ 的 $k$。

因为每次跳到的位置固定，所以可以倍增解决上述问题。复杂度 $O((n+q)\log n)$。

:::info[Code]
```cpp
#include<bits/stdc++.h>
// #define int long long
#define ld long double
#define ull unsigned long long
#define rep(i,n) for(register int32_t i=1;i<=(n);++i)
#define re0d(i,n,d) for(int i=0;i<=(n);i+=d)
#define reb(i,n) for(int i=0;i<(n);++i)
#define re0(i,n) for(int i=0;i<=(n);++i)
#define re2(i,n) for(int i=2;i<=(n);++i)
#define lop(i,n) for(int i=(n);i;--i)
#define lob(i,n) for(int i=(n);~i;--i)
#define hh(i,a,b) for(register int32_t i=(a);i<=(b);++i)
#define hp(i,a,b) for(register int32_t i=(a);i>=(b);--i)
#define pb push_back
#define eb emplace_back
#define mem(a,b) memset(a,b,sizeof a)
#define cpy(a,b) memcpy(a,b,sizeof a)
#define ppct __builtin_popcount
#define pii pair<int,int>
#define X first
#define Y second
#define FILEIN(s) freopen(s".in","r",stdin)
#define FILEOUT(s) freopen(s".out","w",stdout)
#define FILE(s) freopen(s".in","r",stdin),freopen(s".out","w",stdout)
#define ls rt<<1
#define rs rt<<1|1
#define lson l,m,ls
#define rson m+1,r,rs
#define prq priority_queue
#define mkp make_pair
#define pair32 pair<int32_t,int32_t>
#define lb lower_bound
#define ALL_(vc) vc.begin(),vc.end()
#define cmin(a, b) ((a) > (b) ? (a) = (b) : 0)
#define cmax(a, b) ((a) < (b) ? (a) = (b) : 0)
#define Add(x,y) (((x)+=(y))>=mod&&((x)-=mod))
#define Del(x,y) (((x)-=(y))<0&&((x)+=mod))
using namespace std;
int INDEX__;
const int mod=998244353;
#ifndef int
using ll = long long;
const ll INF_ll=1e18;
const int INF=1e9;
#else
const int INF_ll=1e18;
const int INF=1e9;
#endif
double Time(){return 1.*clock()/CLOCKS_PER_SEC;}
int p2w(int a){return a*a;}
int qp(ull a,int b=mod-2){ull s=1;a%=mod;for(;b;b>>=1,(a*=a)%=mod)if(b&1)(s*=a)%=mod;return s;}
const int N=2e5+7;
int m;
int n,q,nxt[N],p[N],L[N],R[N],bel[N],f[N][19],g[N][19];
int solve(){
	cin>>n>>q;
	rep(i,n)cin>>p[i];
	int las=0;p[n+1]=INF;
	rep(i,n)
		if(p[i]<p[i+1]){
			++m;
			L[m]=las+1;R[m]=i;
			las=i;
		}
	rep(i,m)hh(j,L[i],R[i])bel[j]=i;
	rep(i,n)f[i][0]=i;
	rep(i,n){
		if(bel[i]==m)break;
		int gg=bel[i];
		if(L[gg]==i)nxt[i]=R[gg];
		else nxt[i]=nxt[i-1];
		while(nxt[i]<R[gg+1]&&p[nxt[i]+1]>p[i])++nxt[i];
		f[i][0]=nxt[i];g[i][0]=1;
	}
	rep(j,__lg(n))
	rep(i,n)
	f[i][j]=f[f[i][j-1]][j-1],
	g[i][j]=g[i][j-1]+g[f[i][j-1]][j-1];
	while(q--){
		int l,r;
		cin>>l>>r;
		if(bel[l]==bel[r]){
			cout<<"1\n";
			continue;
		}
		int lst=L[bel[r]],now=R[bel[l]],bro=1;
		lob(j,__lg(n)){
			if(f[now][j]<lst){
				bro+=g[now][j];
				now=f[now][j];
			}
		}
		cout<<bro+1<<'\n';
	}
	return 0;
}
main(){
	// FILE("txt");
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	int T = 1;
	// cin >> T;
	while(T--)++INDEX__,solve();
	// cerr << Time() << '\n';
	return 0;
}
/*
Things to check
Have you #define int long long
Is your MB enough
Is it multiple/single testcase?
Think Twice,Code Once
int64_t!=long long
*/
```
:::

---

### 题解 3：[AT_arc218_d] [ARC218D] I like Increasing 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2026-05-06 16:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8zpsw2cq

首先注意到，若已经选 $P_i$，右边有 $P_x<P_i<P_y$ 且 $x<y$，则同时选上 $x,y$ 一定不劣。推广得，把所有 $P_i$ 全选上会得到最大得分。

把 $P_{i-1}<P_i$ 的 $i$ 称作标记点。若已选 $P_x$，右边有标记点 $y$，若 $P_x<P_y$ 则可以不选 $P_{y-1}$，否则需要选，这样可以保证得分依然最大。

由上文可以知道，$P_x$ 应该尽可能小，这样能使 $P_{y-1}$ 尽可能少地选到。根据此原则可以确定选取策略。设最后两个选取点为 $P_x,P_y$ 且 $x<y$，决策 $P_z$。

1. 若 $z$ 为标记点。
    1. 若 $P_y<P_z$，选 $P_z$。
    2. 否则，选 $P_{z-1},P_z$。
2. 若 $z$ 不为标记点。
    1. 若 $P_x<P_z,P_y>P_z$，将 $P_y$ 替换为 $P_z$。
 
这样得到了一个平方做法。尝试把这个决策过程再简化。

可以将 2.1 中的替换过程用二分简化为由 $P_x$ 选下一个点的过程，即从 $x$ 右边第一个标记点到下一个标记点前的降序列中找最后一个大于 $P_x$ 的 $P_z$。将这个过程与 1.1 再合并，于是只需要看最后一个选取点。

再将 1.2 用先选 $P_{z-1}$ 再在之后决策 $P_z$ 代替，于是整个决策就变成了点的跳跃过程，可以直接上倍增。

总复杂度 $\mathcal{O}((n+q)\log n)$。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define mkt make_tuple
#define pob pop_back
using namespace std;
typedef long long ll;
typedef double db;
const ll maxn=200007,ee=1e18;
ll n,m,a[maxn],s[maxn],nxt[maxn];
ll f[20][maxn];
ll solve(ll x,ll y){
	if(x==y||nxt[x]>y) return 1;
	x=nxt[x]-1;
	ll res=2;
	for(ll i=18;i>=0;i--)if(nxt[f[i][x]]<nxt[y]) x=f[i][x],res+=(1<<i);
	return res;
}
int main(void){
    //freopen("data.in","r",stdin);
    //freopen("data.out","w",stdout);
    ios::sync_with_stdio(0);
    cin>>n>>m;
    for(ll i=1;i<=n;i++) cin>>a[i];
    nxt[0]=nxt[n]=nxt[n+1]=n+1;
    for(ll i=n-1;i>=1;i--){
    	if(a[i]<a[i+1]) nxt[i]=i+1;
    	else nxt[i]=nxt[i+1];
    }
    for(ll i=1;i<=n;i++){
    	if(a[i-1]<a[i]){
    		for(ll j=i;j<=nxt[i]-1;j++){
    			if(nxt[i]==n+1) f[0][j]=n+1;
    			else if(a[j]>a[nxt[i]]) f[0][j]=nxt[i]-1;
    			else f[0][j]=upper_bound(a+nxt[i],a+nxt[nxt[i]],a[j],[&](ll x,ll y){return x>y;})-a-1;
    		}
    	}
    }
    for(ll j=1;j<=18;j++)for(ll i=1;i<=n;i++){
    	f[j][i]=f[j-1][f[j-1][i]];
    }
    for(ll i=1,l,r;i<=m;i++){
    	cin>>l>>r;
    	cout<<solve(l,r)<<"\n";
    }
    return 0;
}
```
:::

---

### 题解 4：ARC D

- 作者：ty_mxzhn（UID 768195）
- 发布时间：2026-05-03 22:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/93stf058

首先，容易发现最大值就是原序列的价值。

考虑一个 dp：以 $i$ 结尾的子序列是最大值，最小的大小。

我们发现如果我们删掉这一段会摧毁两个上升，那么合并时至多会多一个上升。

那就救不回来了，因为剩下的数全部保留都不会变成最大值。

于是只有两种删除方法：删除时摧毁掉一个上升，合并时新增一个上升。删除时不摧毁上升，合并时显然也新增不了上升。

这个 dp 用上面那个删除方法转移，能转移到的是一段区间 $[j,i]$。这个 $j$ 是上一段递减段里第一个比 $p_i$ 小的位置。

因为 $j$ 显然也是不降的，根据这个我们可以得到 dp 数组的单调不降性，于是每次只需要转移到 $dp_j$ 就好了。

那么转移是直接从单点继承了，只需要写个倍增就好了。

两端删除有一点不同，但是只要删掉递减段多余的那些就好了。

复杂度单 log。

代码实现：

```cpp
#include <bits/stdc++.h>
using namespace std;

int n,q;
int p[200007];
int fa[200007],to[200007],fi[200007];
int f[200007][21];
int query(int l,int r){
	if(to[l]>=r) return 1;
	r=fi[r];
	int ans=2;
	for(int j=19;j>=0;j--){
		//cout<<f[r][j]<<"??"<<endl;
		if(f[r][j]>to[l]){
			r=f[r][j];
			ans+=(1<<j);
		}
	}
	return ans;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++) cin>>p[i];
	int lsL=0,lsR=0;
	for(int i=1;i<=n;i++){
		if(i==n||p[i]<p[i+1]){
			int nwL=lsR+1,nwR=i;
			if(lsL!=0){
				for(int j=nwL;j<=nwR;j++){
					int lb=lsL,ub=lsR,ans=lsR+1;
					//cout<<lsL<<" "<<lsR<<endl;
					while(lb<=ub){
						int mid=(lb+ub)>>1;
						if(p[mid]<p[j]) ans=mid,ub=mid-1;
						else lb=mid+1;
					}
					fa[j]=ans;
				}
			}else{
				for(int j=nwL+1;j<=nwR;j++) fa[j]=nwL;
				fa[nwL]=nwL-1;
			}
			//cout<<nwL<<" "<<nwR<<endl;
			for(int j=nwL;j<=nwR;j++) to[j]=nwR,fi[j]=nwL;
			lsL=nwL,lsR=nwR;
		}
	}
	for(int i=1;i<=n;i++){
		f[i][0]=fa[i];
		//cout<<fa[i]<<" ";
		for(int j=1;j<=19;j++){
			f[i][j]=f[f[i][j-1]][j-1];
		}
	}
	//cout<<endl;
	for(int i=1,l,r;i<=q;i++){
		cin>>l>>r;
		cout<<query(l,r)<<endl;
	}
	return 0;
}

```

---

### 题解 5：题解：AT_arc218_d [ARC218D] I like Increasing

- 作者：Ado_qwq（UID 2122762）
- 发布时间：2026-05-05 17:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l508nkxq

[$\text{Link}$](https://www.luogu.com.cn/problem/AT_arc218_d)

## 思路
首先区间最大子序列权值就等于区间权值，考虑往两个数之间插入任意数答案都不会变小。

把原序列从所有 $P_i<P_{i+1}$ 的位置断开，用这样的位置当右端点来分成若干个段，则每一段内都是下降的，段内没有贡献。

现在考虑段与段之间的贡献，一个区间的权值应该为它内部的段数减 $1$。

贪心的考虑，我们从 $l$ 所在段的结尾开始跳。如果下一段有值大于当前点，就跳到下一段大于当前点的最靠后的位置，否则跳到当前段的最后一个点，显然这是不劣的。注意要特判一下最后一步怎么跳。

考虑优化，直接倍增即可。预处理跳的位置拿个指针从后往前扫就行了。

时间复杂度 $O(n \log n+q \log n)$。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+10;
int n,q,p[N],to[N],s[N][20],len[N][20];
bitset<N>bt;
inline void solve(){
	cin>>n>>q;
	for(int i=1;i<=n;++i)cin>>p[i];
	int now=n;
	for(int i=n;i>=1;--i){
	  if(p[i]<p[i+1])now=i;
	  to[i]=now;
	}
	now=n;
	for(int i=n;i>=1;--i){
	  if(to[i]==n){
		s[i][0]=n+1;
		continue;
	  }
	  if(to[i]!=to[i+1])now=to[i+1];
	  while(now>to[i]+1&&p[i]>p[now])--now;
	  if(p[i]<p[now])s[i][0]=now;
	  else s[i][0]=to[i]; 
	}
	for(int i=n;i>=1;--i)len[i][0]=1;
	for(int j=1;j<=__lg(n);++j)
	for(int i=1;i<=n;++i){
	  s[i][j]=(s[i][j-1]<=n)?s[s[i][j-1]][j-1]:(n+1);
	  len[i][j]=len[i][j-1]+len[s[i][j-1]][j-1];
	}
	int l,r;
	while(q--){
	  cin>>l>>r;
	  int ans=1,pos=to[l];
	  for(int k=__lg(n);k>=0;--k){
		if(s[pos][k]<=r&&to[s[pos][k]]<r){
		  ans+=len[pos][k];
		  pos=s[pos][k];
		}
	  }
	  if(to[pos]<r){
		if(p[to[pos]+1]>p[pos])++ans;
		else ans+=2;
	  }
	  cout<<ans<<"\n";
	}
}
signed main(){
	int T=1;
//	cin>>T;
	while(T--)solve();
	return 0;
}
```

---

### 题解 6：题解：AT_arc218_d [ARC218D] I like Increasing

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-05-04 21:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nb83olwq

## 题意

定义序列 $S$ 的分数 $F(S)=$ 其 $S_i<S_{i+1}$ 的 $i$ 的个数，$G(S)=S$ 的所有子序列的 $F(S')$ 的最大值。现给定一个排列 $P$，$Q$ 次询问，每次询问一段区间 $[l,r]$，找到 $P_l\sim P_r$ 的所有子序列 $P'$ 中满足 $F(P')=G(P_l\sim P_r)$ 的长度最短的 $P'$，求出其长度。

## Solution

考虑贪心。

首先我们发现 $G(S)=F(S)$，证明很简单，考虑设 $G(S)=F(S')$，然后我们讨论 $S'_i$ 和 $S'_{i+1}$ 的大小关系，发现无论在他们之间加入什么数都不会导致 $F$ 变小。

现在我们知道了 $G(S)$ 的值，考虑如何最小化长度。

我们找到所有 $i$ 使得 $S_i<S_{i+1}$，则容易发现任意相邻的 $i$ 之间构成若干个单调递减的区间，我们称这种区间为一个块。

显然块内两点是无法产生贡献的，所以一定是相邻块之间产生 $1$ 的贡献。

我们考虑如下过程。

从左往右扫这个序列，设上一次选择了 $S_k$，若下一个块存在比 $S_k$ 更大的数，则我们选择最小的 $S_l$ 使得 $S_l>S_k$ 并加入答案。

若不存在，由于我们不能让 $F$ 变小，于是考虑选择当前块的最小值（最后一个数）通过它来跳到下一个块。

调整法易证这是不劣的。

于是我们得到了一个 $\mathcal O(n^2)$ 做法，我们发现每个数的决策点固定，于是我们直接倍增优化就能做到 $\mathcal O(n\log n)$。

注意特判最后一个数的决策。

::::success[Code]
```cpp
const int N=2e5+5;
int jp[N][20],n,Q,p[N],np[N];
bool ck[N][20];
int main(){
	scanf("%d%d",&n,&Q);
	for(int i=1;i<=n;++i)
		scanf("%d",&p[i]);
	for(int i=1,l=1;i<=n;++i){
		if(p[i]>p[i-1]){
			for(int j=l;j<i;++j)
				np[j]=i-1;
			l=i;
		}
		if(i==n)
			for(int j=l;j<=i;++j)
				np[j]=n;
	}
	for(int i=1;i<=n;++i){
		if(np[i]==n)break;
		if(p[np[i]+1]<p[i])jp[i][0]=np[i],ck[i][0]=1;
		else{
			int l=np[i]+1,r=np[np[i]+1];
			while(l<r){
				int mid((l+r+1)>>1);
				if(p[mid]>p[i])l=mid;
				else r=mid-1;
			}
			jp[i][0]=r;
		}
	}
	for(int j=1;j<20;++j)
		for(int i=1;i<=n;++i)
			jp[i][j]=jp[jp[i][j-1]][j-1],ck[i][j]=ck[jp[i][j-1]][j-1];
	while(Q--){
		int l,r;
		scanf("%d%d",&l,&r);
		if(np[l]>=r){
			puts("1");
			continue;
		}
		l=np[l];
		int ans(1);bool ok(0);
		for(int j=19;j>=0;--j)
			if(jp[l][j]&&jp[l][j]<=r){
				ok=ck[l][j];
				l=jp[l][j];
				ans+=(1<<j);
			}
		if(np[l]+1<=r&&p[np[l]+1]>p[l])++ans,ok=0;
		if(ok)--ans;
		printf("%d\n",ans);
	}
	return 0;
}
```

::::

---

### 题解 7：我的天才同学 LMJOlivia_uu

- 作者：SFlyAer（UID 489890）
- 发布时间：2026-08-03 16:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vwc0b8wk

一个想法是，对于相邻的两个 $(a_i,a_{i+1})$，如果 $a_i>a_{i+1}$，显然不能有贡献。那么，那种连续的下降序列，之间不会有任何贡献，而两个不同的下降序列之间可以尝试产生贡献。

贪心的构造一种方式使得达到最大。设极长下降序列段数为 $cnt$，那么答案是 $cnt-1$。对于这一段，假如说要求 $>x$，那么如果有 $>x$ 的数选择最小的，否则选择上一段最小的 $y$，然后再选择这一段最小的比 $y$ 大的数。容易证明这个是最优的（不会在有 $>x$ 的时候多选择上一段的，因为每一次“多选”的代价是 $1$，不会更优）。

后面的就是基操了。具体的，处理出这些段，然后对于每一个起点求出下一个选择什么。显然第一段是选择最小的，最后一段选择最大的，可以把第一段，最后一段单独处理。中间的倍增一下就好了。

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;

const int N = 2e5+5;

int n,q,a[N],l[N],r[N],m,rt[N],nx[N],f[N][20];

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);

	cin>>n>>q;
	for (int i=1; i<=n; i++){
		cin>>a[i];
		nx[i]=n+1;
	}
	for (int i=1; i<=n; i++){
		if (a[i]>a[i-1]){
			l[++m]=i,r[m]=i;
		}
		else{
			r[m]=i;
		}
	}
	nx[n+1]=rt[n+1]=n+1;
	for (int i=1; i<=m; i++){
		rt[r[i]]=r[i];
	}
	for (int i=n; i; i--){
		if (!rt[i]) rt[i]=rt[i+1];
	}
	for (int i=1; i<m; i++){
		for (int j=l[i]; j<=r[i]; j++){
			// 如果他比下一个最大的还大，选择一个最小的
			// 否则选择下一段最小的更大的 
			if (a[j]>a[l[i+1]]){
				nx[j]=r[i];
				continue;
			}
			int L=l[i+1],R=r[i+1];
			while (L<=R){
				int mid=L+R>>1;
				if (a[j]<a[mid]) L=mid+1;
				else R=mid-1;
			}
			nx[j]=L-1;
		}
	}
	for (int i=1; i<=n+1; i++){
		f[i][0]=nx[i];
	}
	for (int i=1; i<20; i++){
		for (int j=1; j<=n+1; j++){
			f[j][i]=f[f[j][i-1]][i-1];
		}
	}
	while (q--){
		int x,y;
		cin>>x>>y;
		int cur=rt[x],cnt=0;
		if (cur>=y){
			cout<<"1\n";
			continue;
		}
		for (int i=19; i>=0; i--){
			if (rt[f[cur][i]]<y){
				cur=f[cur][i];
				cnt+=1<<i;
			}
		}
		cout<<cnt+2<<"\n";
	}
	return 0;
}
```

::::info[好文推荐，和本题无关]

她坐在机房角落，键盘敲得像在切菜，别人还在用脑子理解题意，她已经开始用脚打了。请注意，这不是修辞手法，这是客观陈述——她真的觉得自己用脚打都能 AK。赛后一秒补出所有题，一秒。不是一分钟，不是一刻钟，是秒。交卷铃还没响完，她的补题记录已经绿成一片森林了。我们还在对着题解视频反复拉进度条的时候，她已经把出题人的祖宗十八代和命题思路一起脑电波对接完毕，并在群里轻飘飘地丢下一句：“这题不是有手就行？”

![](https://cdn.luogu.com.cn/upload/image_hosting/usyaaxed.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

是的，有手就行。但她用的是脚。她说今天手气不好，没发挥出脚的水平。

![](https://cdn.luogu.com.cn/upload/image_hosting/v4jm33th.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

这句话是她人生的座右铭，是她每次 AK 之后的固定节目，是她众多批话里最闪耀的那一颗明珠。她像一个掌握了宇宙真理的先知，用一种悲悯的眼神看着我们这些凡人，然后叹息一声，说今天状态不行，只能用脚打了。那种语气真诚到什么程度呢？真诚到有一瞬间你真的会相信，她其实还可以用头发丝打，用指甲盖打，用呼吸的气流打，只是因为今天手气不好，所以屈尊用了脚。

![](https://cdn.luogu.com.cn/upload/image_hosting/7dlubd3q.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

她对所有题的脑电波是同一秒内对上的。什么意思呢？就是比赛开始，题目放出来，她眼睛扫过屏幕的那零点几秒，六道题的灵魂已经同时向她臣服了。它们争先恐后地在她脑海里展开，像孔雀开屏一样展示自己的解法，生怕被她嫌弃太弱智。她不需要读题，题会主动读她。她不需要想解法，解法会自己从纸上长出来。她做题不是解题，是阅卷——对着题目点点头说“嗯，你出的不错”，然后随手给个满分。

![](https://cdn.luogu.com.cn/upload/image_hosting/v5l0yr7p.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

做过所有题。这四个字我说出来都觉得荒谬，但在她身上就是事实。不论出题人从哪个冷僻的论文角落挖出一个尘封二十年的结论，不论题目披了多少层马甲伪装成一道阅读理解，她永远在那道题的评论区留下过一句“做过，原题，没意思”。我们曾经怀疑她是不是提前偷了题，后来发现这个怀疑侮辱了她——她不需要偷题，是题偷了她的脑细胞，全世界的竞赛题都是她大脑皮层的分泌物。出题人以为自己在创新，其实只是在复述她梦话里的一个标点符号。

![](https://cdn.luogu.com.cn/upload/image_hosting/w2s5rikr.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

她骂人像个傻逼。这是她自己说的，也是我们公认的。但她骂人像傻逼的原因不是因为她真的傻逼，恰恰相反，是因为她聪明到已经无法理解人类的低效。她看着我们为一个树套树写两百行代码的时候，眼神就像我们看一只试图用头撞开门的苍蝇。“你们这写的啥玩意儿啊，这题不就两行吗？”她凑过来，啪啪两下，代码比她的批话还短。我们沉默地看着屏幕，她沉默地看着我们，然后补了一句：“你们认真的吗？这不是幼儿园大班就该会的吗？”

![](https://cdn.luogu.com.cn/upload/image_hosting/i9v80yvw.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

她的批话永远带着一种让人分不清是真实还是凡尔赛的混沌感。她说“我好菜啊”的时候，国集名单听见了都发抖。她说“我要退役了”的时候，CCF 连夜打电话挽留。她说“今天状态不行”的时候，IOI 金牌自己飞到她脖子上挂好，生怕她反悔。她的存在本身就是对凡尔赛文学的一次降维打击，因为她根本不觉得自己在凡尔赛——她是真心实意地觉得，用脚 AK 是今天发挥失常的表现，正常情况应该是用意念直接操控评测机。

而最令人发指的是她那高贵的起诉权限。如果有人说没做出来某道题，她有权起诉你。不是开玩笑的起诉，是真正的、由她个人单方面宣布成立的、不容上诉的、带有鄙视链终审性质的起诉。程序是这样的：你在群里说一句“今天那道数论题好难，没做出来”，下一秒她的消息就到了——“起诉。这题也能没做出来？你是用手做的吗？你下次要不要试试用脑子？” 你没法反驳，因为她是 IOI AK、NOI AK、IMO AK、CMO AK 的全满贯选手，她的勋章墙比你的知识点还密集，她站在知识链顶端俯视你的时候，你甚至看不清她的表情，只能看到一堆金牌反射出的刺眼光芒。

![](https://cdn.luogu.com.cn/upload/image_hosting/c4mzdin4.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

她像一只考拉，这是我能想到的最精确的比喻。考拉，天天挂在树上发呆，动都不动一下，脑容量看起来只有核桃大，但你仔细一看，那棵树是珠穆朗玛峰。她趴在峰顶，迷迷糊糊地啃着桉树叶，偶尔低头看一眼山脚下正在缺氧挣扎的我们，嘟囔一句：“你们爬这么慢，是不是高原反应啊？我没什么感觉诶，可能是因为我一直在这上面呆着吧。”

但你知道吗，最气人的不是她的天赋，而是她根本不在乎。她不刷题，不熬夜，不焦虑，不掉头发。我们在机房通宵调 bug 的时候，她在睡觉。我们在考场手心出汗的时候，她在转笔。我们对着成绩单心碎的时候，她在想中午吃什么。她的所有成就都是顺手拿的，像路过超市顺手拿了一包薯片那么自然。我问她你怎么做到的，她想了想说：“可能……是天生的？” 那个问号是她唯一一次在我面前表现出不确定，而那个不确定让我更确定了——她是真的不知道凡人为什么这么菜。

愿你这个考拉永远挂在世界之巅打瞌睡，愿你用脚打的代码永远比我们用命写的漂亮，愿你的批话永远像你的 AC 记录一样连绵不绝，愿你的起诉权限永远保持最高效力。但最重要的是，愿你有一天能明白，我们这些凡人，不是没试过用脑子做题，只是我们的脑子，没有自带金牌。🥬


::::

---

### 题解 8：题解：AT_arc218_d [ARC218D] I like Increasing

- 作者：ChenZaiZe001（UID 932104）
- 发布时间：2026-08-14 15:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oj19hmg9

## 题意描述
对于一个整数序列 $x$，定义得分为满足 $x_i<x_{i+1}$ 的下标 $i$ 的个数。

给定 $N$ 的排列 $P$。$Q$ 次查询，每次给定区间 $[l,r]$，求所有非空子序列中，得分最大的前提下，长度的最小值。

$N,Q\le2\times10^5$。

## 题解
对于有偏序关系的题，先从单调性入手是不错的思路。我们可以将序列划分成若干连续极长下降子段，子段内部不会产生得分，只有两段之间才能贡献得分。因此把 $[l,r]$ 全部选上就是“得分最大”的情况，得分为 $段数-1$。

接下来考虑怎么选能让选的数最少。我们尽量让每一段只选一个数，而且贪心地让所选数尽可能小，这样更容易使后面的段选出更大的数来对得分产生贡献。具体地，第一段肯定选该段最小值。如果第 $i$ 段选的数的值是 $x$，设第 $i+1$ 段的最大值为 $\max_{i+1}$，分类讨论：
* $\max_{i+1}>x$：选择第 $i+1$ 段中最后一个大于 $x$ 的数。
* $\max_{i+1}\le x$：此时第 $i+1$ 段没有比 $x$ 更大的数了。只能先选择第 $i$ 段最小的数 $\min_i$，再选第 $i+1$ 段中最后一个大于 $\min_i$ 的数。第 $i+1$ 段中大于 $\min_i$ 的数一定存在，否则第 $i$ 和 $i+1$ 段将合并为一个大段。

我们把这个取的过程画在平面直角坐标系中，应该更好理解：

![](https://cdn.luogu.com.cn/upload/image_hosting/bl9qycj9.png)

时间复杂度 $O(nq)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,q,a[200010],dl[200010],dr[200010],l,r;
int main(){
	scanf("%d%d",&n,&q);
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	for(int i=1;i<=n;){
		int j;
		for(j=i;j<=n;j++)
			if(j==n||a[j]<a[j+1])
				break;
		for(int k=i;k<=j;k++)
			dl[k]=i,dr[k]=j;
		i=j+1;
	}
	while(q--){
		scanf("%d%d",&l,&r);
		int ans=1;
		for(int i=dr[l];dr[i]+1<=r;){
			int nxt=lower_bound(a+dr[i]+1,a+dr[dr[i]+1]+1,a[i],[](int x,int y){
				return x>y;
			})-a-1;
			ans++;
			i=nxt;
		}
		printf("%d\n",ans);
	}
}
```

## 优化
像这种不断往后跳，且与跳的步数有关的题，一个经典套路就是倍增。预处理出 $nxt_{i,j}$ 表示从 $i$ 开始，跳了 $2^j$ 步的位置。查询时一直跳，直到下一段已经不在 $[l,r]$ 范围内。

时间复杂度 $O((n+q)\log n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,q,a[200010],dl[200010],dr[200010],l,r,nxt[200010][20];
int main(){
	scanf("%d%d",&n,&q);
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	for(int i=1;i<=n;){
		int j;
		for(j=i;j<=n;j++)
			if(j==n||a[j]<a[j+1])
				break;
		for(int k=i;k<=j;k++)
			dl[k]=i,dr[k]=j;
		i=j+1;
	}
	for(int i=1;i<=n;i++)
		nxt[i][0]=lower_bound(a+dr[i]+1,a+dr[dr[i]+1]+1,a[i],[](int x,int y){
			return x>y;
		})-a-1;
	for(int j=1;j<20;j++)
		for(int i=1;i<=n;i++)
			nxt[i][j]=nxt[nxt[i][j-1]][j-1];
	while(q--){
		scanf("%d%d",&l,&r);
		int ans=1,i=dr[l];
		for(int j=19;j>=0;j--)
			if(dr[nxt[i][j]]+1<=r)
				i=nxt[i][j],ans+=1<<j;
		if(dr[i]+1<=r) i=nxt[i][0],ans++;
		printf("%d\n",ans);
	}
}
```

---

### 题解 9：题解：AT_arc218_d [ARC218D] I like Increasing

- 作者：LastKismet（UID 911438）
- 发布时间：2026-05-04 19:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yfjt45na

被 C 诈骗，我已急哭。

注意到对任意区间，实际上答案是可以直接求的，我们将其划分为若干极大不增子段，答案为段数减一。不难发现子段划分与查询区间没有关系，可以预处理。

考虑如何最小化选择的点数。贪心即可，从首个段的末尾元素开始，如果后一段存在数比它大，跳到比它大的最小值上，否则跳到当前段的最小值上。正确性显然。

既然策略一定直接倍增即可，边界处理是平凡的。

```cpp
void MAIN(){
	// #define MultiTasks
	const int N=2e5+5,T=20;
	int n,q;read(n,q);
	sto int p[N];rep(i,1,n)read(p[i]);
	sto int L[N],R[N],pid[N],cp;
	L[cp=1]=1;
	rep(i,2,n){
		if(p[i-1]<p[i])R[cp++]=i-1,L[cp]=i;
	}R[cp]=n;
	rep(i,1,cp)rep(j,L[i],R[i])pid[j]=i;
	sto int b[N];MCPY(b,p);
	rep(i,1,cp)sort(b+L[i],b+R[i]+1);
	sto int f[N][T];
	f[n][0]=n;
	per(i,n-1,1){
		if(pid[i]==cp){f[i][0]=n;continue;}
		int it=upper_bound(b+L[pid[i]+1],b+R[pid[i]+1]+1,p[i])-b;
		if(it==R[pid[i]+1]+1)f[i][0]=R[pid[i]];
		else f[i][0]=L[pid[i]+1]+R[pid[i]+1]-it;
	}
	repl(t,1,T)rep(i,1,n)f[i][t]=f[f[i][t-1]][t-1];
	rep(i,1,q){
		sto int l,r;read(l,r);
		int res(1);l=R[pid[l]];
		per(t,T-1,0)if(f[l][t]<r)l=f[l][t],res+=1<<t;
		if(pid[l]<pid[r])++res;
		put(res);
	}
}
```

---

### 题解 10：题解：AT_arc218_d [ARC218D] I like Increasing

- 作者：WaterM（UID 943083）
- 发布时间：2026-05-04 12:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dyqfi27c

好题。AT 官解总是能用一些精巧的结构刻画问题，然而个人并不能想出来。

一开始看到这个题，先写个暴力。通过了样例，然后开始改。于是我花了后 1h 改这个暴力。本来想到可能会用倍增或线段树啥的，但发现前缀和好像就行。然后爽吃两发，并且拍不出来。最后 10min 给暴力交一发发现挂了。刚刚才发现暴力漏判了
```
4 1
1 4 2 3
1 4
```
这种情况。并且也不能用前缀和的，因为起点不同可能导致答案加减 eps 并且判不出来。

---

先别管多组询问。那么我们首先将数列划分成极长**下降**段。$M$ 显然就是段数减一。所以我们必须要在每个段中，至少取出一个元素。首先第一个元素一定是首段的末元素。

然后要跨到下一段，一定会对 $M$ 产生 $1$ 的贡献。然后注意这里一定是取下一段中，比她大的最小的元素。

如果没有，要么就是到最后一段了，要么就是下一段没有符合条件的元素。那么对于后者，需要先跳到当前段中的 $\min$，这样到下一段能产生贡献了。例如
```
3 1 2
```

注意到一个元素的后继几乎和 $l, r$ 无关。这时候倍增处理（形似树上跳祖先）。直到 $r$ 的位置，停下。

但是这可能有些问题，比如
```
4 1
2 4 1 3
1 3
```
$p_3$ 的后继是 $p_1$，但是询问 $[1, 3]$ 并不需要 $p_1$。需要判掉。

```
3 1
1 3 2
1 2
```
$p_1$ 的后继是 $p_3$，超出了 $r$。但是我们还有 $p_2$ 可以挽救。所以答案是 $2$ 而不是 $1$。

判掉这两种情况即可通过。复杂度一个老哥。

---

### 题解 11：题解：AT_arc218_d [ARC218D] I like Increasing

- 作者：Hoshino_Echo（UID 547238）
- 发布时间：2026-10-08 09:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nd2jv1yc

xmx 推荐的喵喵题。

考虑这个题直接做太困难了，于是我们需要发掘一些性质。我们考虑这可以等价于把序列划分成若干连续下降段然后答案就是段数。我们可以通过证明直接把题目要求的最短序列求出来。

显然我们假设目前为 $x$，那么我们如果 $x$ 已经大于下一段的最大值那么我们显然被迫选择这一段最小的作为过渡。否则我们直接取下一段第一个大于 $x$ 的一定不劣。于是你考虑这样的过程可以倍增处理。然后就做完了，时间复杂度 $O((n+q) \log n)$。

---

