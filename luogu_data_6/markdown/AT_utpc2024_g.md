# AT_utpc2024_g Guarding Plan

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 凸包, 线性 DP, 平面几何
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_utpc2024_g

## 题目描述

在二维坐标平面上有 $N$ 个警卫员。第 $i$ 个警卫员站在点 $(x_i, y_i)$ 上。你可以任意多次重复以下操作（包括 $0$ 次）：

- 任选两个有警卫员站立的点，从以这两个点为端点的线段上任选一点。如果该点没有警卫员，则在该点新设一名警卫员。

站在点 $(a, b)$ 的警卫员可以监视 $x$ 坐标不大于 $a$ 且 $y$ 坐标不大于 $b$ 的所有区域内的警卫员。除了自己的警卫员之外，若某名警卫员没有被其他警卫员监视，则称其为“必要警卫员”。

请你求出，最终警卫员配置中“必要警卫员”的最小人数，并计算达成该最小值所需操作次数的最小值。

## 输入格式

输入按以下格式从标准输入读入：

> $N$  
> $x_1$ $y_1$  
> $\vdots$  
> $x_N$ $y_N$

## 输出格式

输出 $2$ 行。第 $1$ 行输出能够实现的“必要警卫员”最小人数。第 $2$ 行输出实现该最小人数所需操作次数的最小值。

## 样例

### 样例输入 #1

```text
5
1 6
2 4
3 3
4 2
6 1
```

### 样例输出 #1

```text
4
1
```

### 样例输入 #2

```text
3
0 0
1 2
2 1
```

### 样例输出 #2

```text
2
0
```

### 样例输入 #3

```text
7
10 49
9 27
59 8
19 22
0 50
25 23
33 13
```

### 样例输出 #3

```text
4
1
```

## 提示

### 样例说明 1

选择 $(1,6)$ 和 $(6,1)$ 两个警卫员之间的点 $(3,4)$，在此处新设一名警卫员。此操作后，站在 $(1,6),(3,4),(4,2),(6,1)$ 的 $4$ 位警卫员为“必要警卫员”。

# 数据范围

- 所有输入均为整数
- $1\leq N \leq 2\times 10^5$
- $0\leq x_i, y_i \leq 10^9$  ($1\leq i\leq N$)
- $(x_i, y_i)\neq (x_j, y_j)$  ($i\neq j$)

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：AT_utpc2024_g Guarding Plan 题解

- 作者：Iris_Aurora（UID 319214）
- 发布时间：2026-07-10 18:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5o7fgtgp

> 给定二维平面上被选中的 $n$ 个整点 $(x_i,y_i)$。
>
> 你可以执行若干次如下操作：
>
> - 从当前平面上的点中选择两个，并选择以这两个点为端点的线段上的一个点，如果这个点还没有被选中，将其选中。
>
> 一个点 $(a,b)$ 会管辖 $x$ 坐标不超过 $a$ 且 $y$ 坐标不超过 $b$ 的区域内的整点（包括自己）。
>
> 问经过若干次操作后，只被自己管辖的点的最小数量，在达到最小数量的基础上，求操作次数的最小值。
>
> $1\le n\le 2\times 10^5,0\le x_i,y_i\le 10^9,(x_i,y_i)\not=(x_j,y_j)(i\not=j)$

就是发现，这个被管辖相当于严格偏序。

那么剩下的点一定满足 $x_{p_1}<x_{p_2}<\cdots<x_{p_{cnt}}\land y_{p_1}>y_{p_2}>\cdots>y_{p_{cnt}}$。

发现在若干次操作后可以加入的点等价于位于点 $p_1\sim p_{cnt}$ 构成的上凸壳的左下。

把这个上凸壳建出来，然后分段 dp，

设凸壳上的一条边是点 $(x_L,y_L)$ 连向 $(x_R,y_R)$，显然 $x_L<x_R\land y_L>y_R$，令 $dx=x_R-x_L>0,dy=y_L-y_R<0$，于是 $x$ 增大时 $y$ 减小。

对于 $L\le p_l,\cdots ,p_r\le R$，一个点 $q$ 可以同时管辖这一段当且仅当 $x_q\ge x_{p_r}\land y_q\ge y_{p_l}$，也就是这条边中存在点位于 $(x_r,y_l)$ 的右上方，发现对于固定 $l$，$y$ 坐标固定，此时肯定取 $y=y_l$ 和边的交点（因为取 $y>y_l$ 时 $x$ 坐标变小），此时 $x$ 坐标最大，也就是 $x_L+(y_l-y_L)\frac{dx}{dy}$，要求 $x_r\le x_L+(y_l-y_L)\frac{dx}{dy}$，移项然后同乘 $dy$（负数要变号！）得到 $(x_r-x_L)dy\ge (y_l-y_L)dx$，发现满足条件的 $r$ 是一个区间，于是可以 dp，令 $f_i$ 表示前 $i$ 个点，只被自己管辖的点的最小数量，以及最小操作数。

考虑加入第 $i$ 个点，如果直接选那么点数 $+1$，操作数不变，否则双指针维护最大的 $r$，点数 $+1$，操作数 $+1$ 转移到 $f_r$ 即可。

于是时间复杂度 $\mathcal{O}(n\log n)$，瓶颈在排序。

```c++
#include<bits/stdc++.h>
#define FL(i,a,b) for(int i=(a);i<=(b);i++)
#define FR(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
#define PII pair<int,int>
using namespace std;
const int MAXN = 2e5 + 10;
const int inf = 0x3f3f3f3f;

int n;
int ans1,ans2;
PII a[MAXN],f[MAXN];
int st[MAXN],top=0;

bool Chk(PII x,PII y,PII z){
	//(z.second-y.second)/(z.first-y.first)>(y.second-x.second)/(y.first-x.first);
	return 1ll*(z.second-y.second)*(y.first-x.first)>1ll*(y.second-x.second)*(z.first-y.first);
}

bool cmp(PII p,PII q){
	if(p.first!=q.first) return p.first<q.first;
	return p.second>q.second;
}

int main(){
	freopen("guard.in","r",stdin);
	freopen("guard.out","w",stdout);
	scanf("%d",&n);
	FL(i,1,n) scanf("%d%d",&a[i].first,&a[i].second);
	sort(a+1,a+n+1,cmp);
	int cnt=0;
	FL(i,1,n){
		if(cnt&&a[i].first==a[cnt].first) continue;
		while(cnt&&a[cnt].second<=a[i].second) cnt--;
		a[++cnt]=a[i];
	}
	n=cnt;
	top=0;
	FL(i,1,n){
		while(top>=2&&Chk(a[st[top-1]],a[st[top]],a[i])) top--;
		st[++top]=i;
	}
	ans1=top,ans2=0;
	FL(i,1,top-1){
		int L=st[i],R=st[i+1],len=R-L-1;
		int dx=a[R].first-a[L].first,dy=a[R].second-a[L].second;
		if(!len) continue;
		FL(j,1,len) f[j]={inf,inf};
		f[0]={0,0};
		int r=1;
		FL(l,1,len){
			f[l]=min(f[l],{f[l-1].first+1,f[l-1].second}),r=max(r,l);
			//a[L+r+1].first<=a[L].first+(a[L+l].second-a[L].second)*(dx/dy);
			//dy<0!!! (a[L+r+1].first-a[L].first)*dy>=(a[L+l].second-a[L].second)*dx
			while(r+1<=len&&1ll*(a[L+r+1].first-a[L].first)*dy>=1ll*(a[L+l].second-a[L].second)*dx) r++;
			f[r]=min(f[r],{f[l-1].first+1,f[l-1].second+1});
		}
		ans1+=f[len].first,ans2+=f[len].second;
	}
	printf("%d\n%d\n",ans1,ans2);
}
```

---

### 题解 2：AT_utpc2024_g 守卫计划

- 作者：BigRooster（UID 658293）
- 发布时间：2026-07-11 02:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yg1bs047

模拟赛题，感觉挺有意思的，遂记之。

## 题意

给定平面上 $n$ 个点，你可以任意进行如下操作：在已有的任意两个点的连线段上添加一个点。你需要最小化操作完成后右上方没有点的点的数量，在此基础上最小化操作数量。

## 思路

不难发现，添加的点只能在初始点集构成的**凸包**内（上），所以不论添加多少点，原有的点的**上凸壳上斜率为负的线段上的点**都依然有贡献，所以通过操作能消除的点只能是这些上凸壳上斜率为正的线段对应的平行于坐标轴的直角三角形内的点。这听着有点绕，放一张图就明白了。

![](https://cdn.luogu.com.cn/upload/image_hosting/n8443olj.png)

如图，只有 $G$ 是可以通过操作被消除的点，因为只有 $G$ 原来产生贡献，且不在凸壳上。观察点 $A$，它虽然也在上凸壳上，但是斜率为正，所以也不能被消除（显然斜率非负意味着右上方有一个点）。观察点 $H$，它虽然在 $C,E$ 对应的直角三角形内，但是它已经被 $G$ 支配，所以也不计入贡献。

因此我们之后处理时只需要考虑点 $B,C,G,E,F$ 即可。

在代码里，就是先通过排序把已经被支配的点去掉，并用单调栈求出凸壳。设去掉支配点并按照两坐标排序后的点序列为 $(x_i,y_i)$，则对于所有 $1\leq i<n$，显然有 $x_i<x_{i+1},y_i>y_{i+1}$。

然后我们逐个考虑凸壳上的线段，对其对应的直角三角形中的点进行处理。可以发现，一个可消除点只会位于一个消除线段内。

考虑一个点在什么情况下会被支配，即其右上角有点的时候。由于我们希望最小化贡献，所以这个点肯定选在边界上，即对应的消除线段上。那么不难发现，只要在一个点相对于线段水平和垂直方向的投影区间内放一个点，就可以支配这个点。但是一换一肯定亏，因为我们还要最小化放置点数，所以反过来考虑一个点能支配的范围，即该点向左和向下的矩形范围内的点数，这个点数肯定是越多越好，所以一定存在一个被支配点位于支配点对应矩形的边界上。

当然，我们上面提到过，一换一肯定亏，所以我们也可以选择不支配这个点，那么对应的答案就要 $+1$，但是操作数不增加。

我们设 $\{x_k\},\{y_k\}$ 为当前考虑线段范围内的所有点，则我们设 $g_i,f_i$ 分别表示决策完前 $i$ 个点，**贡献点数**的最小值，以及贡献点数最小的前提下，**操作数**的最小值，则对于下一个点，我们有两个选择（下使用的都是主动转移，即推导后续状态，而不是前驱）：

1. 跳过该点，则 $(f_i,g_i+1)\to(f_{i+1},g_{i+1})$。
2. 为该点添加一个支配点，由定义，该点前面的点都已经决策完了，所以我们一定是从该点拉一条水平的线，与决策线段交于某个点，令该点作为新增的支配点。然后我们设法求出该支配点最远能支配的点，设其下标为 $j$，则 $(f_i+1,g_i+1)\to(f_j,g_j)$。

最后统计答案，$ans=\sum g+m,cnt=\sum f$，其中 $m$ 为凸壳上点的数量。

只剩一个问题，如何求出 $j$，也简单，二分即可。

复杂度 $O(n\log n)$。

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	int n;
	cin>>n;
	vector<pair<int,int>>a(n+1);
	for(int i=1;i<=n;i++) cin>>a[i].first>>a[i].second,a[i].first++,a[i].second++;
	sort(a.begin()+1,a.end(),[](const pair<int,int>&x,const pair<int,int>&y)->bool
	{
		return x.first<y.first||(x.first==y.first&&x.second<y.second);
	});
	auto a_cpy=a;
	a.clear();
	a.push_back({0,0});
	int maxy=0;
	for(int i=n;i>=1;i--) if(a_cpy[i].second>maxy) maxy=a_cpy[i].second,a.push_back(a_cpy[i]);
	reverse(a.begin()+1,a.end());
	n=(int)a.size()-1;
	vector<int>stk(n+1);
	int top=0;
	for(int i=1;i<=n;i++)
	{
		while(top>=2&&(a[i].second-a[stk[top]].second)*(a[stk[top]].first-a[stk[top-1]].first)>(a[i].first-a[stk[top]].first)*(a[stk[top]].second-a[stk[top-1]].second))
			top--;
		stk[++top]=i;
	}
	if(top==1)
	{
		cout<<1<<endl<<0;
		return 0;
	}
	auto getnext=[&](int x,int l,int r)
	{
		int ans;
		int lx=x,rx=r-1;
		while(lx<=rx)
		{
			int mid=(lx+rx)>>1;
			int n_x=a[mid].first,n_y=a[mid].second;
			int x_1=a[l].first,y_1=a[l].second;
			int x_2=a[r].first,y_2=a[r].second;
			if((n_x-x_2)*(y_1-y_2)+y_2*(x_1-x_2)<=a[x].second*(x_1-x_2)) ans=mid,lx=mid+1;
			else rx=mid-1;
		}
		return ans;
	};
	vector<int>f(n+1,2147483647ll),g(n+1,2147483647ll);
	int ans=top,cnt=0;
	for(int d=2;d<=top;d++)
	{
		f[stk[d-1]]=g[stk[d-1]]=0;
		for(int i=stk[d-1];i+1<stk[d];i++)
		{
			int nxt=getnext(i+1,stk[d-1],stk[d]);
			if(g[i]+1<=g[nxt])
			{
				if(g[i]+1<g[nxt]) f[nxt]=f[i]+1;
				else f[nxt]=min(f[nxt],f[i]+1);
				g[nxt]=g[i]+1;
			}
			if(g[i]+1<=g[i+1])
			{
				if(g[i]+1<g[i+1]) f[i+1]=f[i];
				else f[i+1]=min(f[i+1],f[i]);
				g[i+1]=g[i]+1;
			}
		}
		ans+=g[stk[d]-1],cnt+=f[stk[d]-1];
	}
	cout<<ans<<endl<<cnt;
}
```
:::

---

### 题解 3：题解：AT_utpc2024_g Guarding Plan

- 作者：Cryn_Frog195（UID 609565）
- 发布时间：2026-07-10 13:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/iirpo8jc

# 题意

给定二维平面上的 $N$ 个点，可以在两点之间线段上没有点的位置加点，要求保证最少的点没有二位偏序更大的点（红点）的基础上额外加的点最少。

# 消点

只保留在不操作时为红点的点，因为只有他们会影响答案。

另外加点前对保留点建立凸包，因为额外点为了更优总会出现在凸包上，考虑到保留点按横坐标排序则纵坐标单增，额外点能偏序更大的保留点总是一个区间，而且存在最优解使得额外点对应的区间总是极大且不交。

# 凸包与计算答案

当存在额外点控制一个区间时，框住这些点的矩形的右上角不会超出凸包，取右侧竖边所在直线（最后一个点对应的竖线）与凸包的交点，计算它能偏序更大的最左边的点贡献答案。

答案的计算可以根据一个保留点是作为红点还是另一个红点控制的最右边的点，通过线性动态规划计算答案。

时间复杂度 $\operatorname{O}(n\log n)$ 瓶颈在于排序。

# Code

```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
struct node{
	int x,y,t;
	bool operator<(const node &b)const{
		return t < b.t || (t == b.t && (x < b.x || (x == b.x && y < b.y)));
	}
}nd[200009];
int q[200009],tail = 0,head = 1,cur,nw,cnt1,cnt2,cnt3,dp[200009],dp2[200009],l[200009],ptr;
bool flg;

int main(){
//	freopen("guard.in","r",stdin);
//	freopen("guard.out","w",stdout);
	scanf("%d",&n);
	for(int i = 1; i <= n; i ++){
		scanf("%d %d",&nd[i].x,&nd[i].y);
	}
	sort(nd + 1,nd + n + 1);
	nw = -1;
	for(int i = n; i >= 1; i --){
		if(nd[i].y > nw)
			nw = nd[i].y,cnt1 ++;
		else
			nd[i].t = 1;
	}
	sort(nd + 1,nd + n + 1);
	for(int i = 1; i <= cnt1; i ++){
		while(head < tail && 1ll * (nd[i].y - nd[q[tail]].y) * (nd[q[tail]].x - nd[q[tail - 1]].x) >= 1ll * (nd[q[tail]].y - nd[q[tail - 1]].y) * (nd[i].x - nd[q[tail]].x))
			tail --;
		q[++ tail] = i;
	}
	cur = tail;
	nw = 0;
	ptr = cnt1;
	for(int i = cnt1; i >= 1; i --){
	//	printf("%d %d\n",nd[i].x,nd[i].y);
		while(tail > head && q[tail - 1] >= i)
			tail --;
		if(q[tail] == i){
			continue;
		}
		long long o = 1ll * (nd[q[tail - 1]].y - nd[q[tail]].y) * (nd[q[tail]].x - nd[i].x) / (nd[q[tail]].x - nd[q[tail - 1]].x) + nd[q[tail]].y;
		flg = 1ll * (nd[q[tail - 1]].y - nd[q[tail]].y) * (nd[q[tail]].x - nd[i].x) > 1ll * (o - nd[q[tail]].y) * (nd[q[tail]].x - nd[q[tail - 1]].x);
		if((nd[i].y < o || (flg && nd[i].y == o)) && o >= nd[i - 1].y){
			while(nd[ptr].y <= o)
				ptr --;
			l[i] = i - ptr;
		}
	}
	for(int i = 1; i <= cnt1; i ++){
	//	printf("%d %d %d\n",l[i],dp[i],dp2[i]);
		dp[i] = dp[i - 1] + 1;
		dp2[i] = dp2[i - 1];
		if(dp[i - l[i]] + 1 < dp[i] || (dp[i - l[i]] + 1 == dp[i] && dp2[i - l[i]] + 1 < dp2[i]))
			dp[i] = dp[i - l[i]] + 1,dp2[i] = dp2[i - l[i]] + 1;
	}
	printf("%d\n%d\n",dp[cnt1],dp2[cnt1]);
} 
/*
10
1 7
4 7
14 6
3 20
12 14
18 0
10 3
15 2
2 19
3 4
*/
```

---

