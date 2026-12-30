# CF91D Grocer's Problem

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF91D

## 题目描述

昨天，超市杂货区举办了一场展览。展览中有 $n$ 个装有香料的罐子。展览前，这些罐子从左到右依次编号为 $1$ 到 $n$。展览结束后，罐子被移动了位置，现在杂货商需要将它们按编号升序重新排列。

杂货商有一台特殊的机器。每次操作，机器可以取出任意 $5$ 个或更少的罐子，并按杂货商的意愿重新排列它们。注意，所选的罐子不需要在位置上是连续的。例如，对于排列 $2, 6, 5, 4, 3, 1$，可以选择位置 $1, 2, 3, 5, 6$ 上的罐子，将其重新排列成 $1, 2, 3, 4, 5, 6$。

请问，至少需要多少次这样的操作，才能将所有罐子按编号升序排列？

## 输入格式

第一行包含一个整数 $n$，表示罐子的数量，$1 \leq n \leq 10^5$。

第二行包含 $n$ 个用空格分隔的整数 $a_{i}$，$1 \leq a_{i} \leq n$，第 $i$ 个数表示初始时第 $i$ 个位置上的罐子的编号。保证所有编号均不相同。

## 输出格式

输出第一行包含一个整数，表示将所有罐子按编号升序排列所需的最少操作次数。接下来的每一次操作，需按照如下格式描述：

每次操作第一行输出要选取的罐子的数量 $k$。  
第二行输出 $k$ 个空格分隔的整数，表示取罐子的原位置 $b_{1},b_{2},...,b_{k}$。  
第三行输出 $k$ 个空格分隔的整数，表示这些罐子的新位置 $c_{1},c_{2},...,c_{k}$。操作执行后，原位置 $b_{i}$ 的罐子会移动到 $c_{i}$ 的位置。要求 $(c_{1},...,c_{k})$ 必须是 $(b_{1},...,b_{k})$ 的一个全排列。

如果有多种方案，输出任意一种均可。

## 样例

### 样例输入 #1

```text
6
3 5 6 1 2 4
```

### 样例输出 #1

```text
2
4
1 3 6 4 
3 6 4 1 
2
2 5 
5 2 
```

### 样例输入 #2

```text
14
9 13 11 3 10 7 12 14 1 5 4 6 8 2
```

### 样例输出 #2

```text
3
4
2 13 8 14 
13 8 14 2 
5
6 7 12 5 10 
7 12 6 10 5 
5
3 11 4 1 9 
11 4 3 9 1 
```

## 提示

以第一个样例为例，排序可以通过两次操作完成。

第一次操作选择位置 $1, 3, 6, 4$ 处的罐子，将原本在位置 $1$ 的罐子放到位置 $3$，原本在位置 $3$ 的罐子放到位置 $6$，原本在位置 $6$ 的罐子放到位置 $4$，原本在位置 $4$ 的罐子放到位置 $1$。

操作后，排列顺序变为：$1, 5, 3, 4, 2, 6$。

第二次操作选择位置 $2$ 和 $5$ 处的罐子，交换它们的位置。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：CF91D

- 作者：Quidrem（UID 221023）
- 发布时间：2022-07-28 22:08
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/b63snttx

这题我肝了快 $2$ 天（我太菜了），你难以想象我做出来的时候有多激动...我已经在各大网站搜索过，这是本题的第一篇公开题解（除了原比赛赛后讲解）！

### 题意

给一个长为 $n$ 的序列排序。每次操作最多选取 $5$ 个数改变位置。输出操作次数最少的方案。

本题翻译没有提到一个很重要的点：数列是 $1$ 的 $n$ 一种任意的排列。

### 思路

我们一步步思考本题解法。

首先要给数列从小到大排序，而数列所有的数都是固定的：也就是 $1$ 到 $n$ 每个数出现且仅一次，那么可以得到排序后的序列也必然是 $1,2,\cdots,n$。可见原序列在 $i$ 位置的数排序完成后一定会到达 $a_i$ 位置。那么我们用数组 $to$ 来代替 $a$ 表示每个位置最终需要到达的位置。

而 $to$ 数组记录的即为不限制每次操作多少个数的方案。

那么我们接着思考如何每次使用 $5$ 个数来排序。

当有 $2$ 个数需要排序时，第 $1$ 个数和第 $2$ 个数必然需要交换位置。

增加到 $3$ 个数。如“`2 3 1`”这个序列，操作结果为 $1\to 2$，$2\to 3$，$3\to 1$。我们发现三个数似乎形成了一个类似图论中环。稍加推导可以发现（对于大佬来说可能一眼就能看出来），一切需要改变位置的数一定会形成一个或多个环。

想到这里，我们可以先把这些环记录下来。

当环内的单元在 $5$ 以内，固然可以一次排序成功，且个数为 $2$ 时可以和另一 $2$ 或 $3$ 个单元的环在一次操作中排序成功。但是单位个数超过 $5$ 时该怎么办呢？

先手造一个十分简单的数据：

```
6
2 3 4 5 6 1
```

手写出正确的操作方式：

```
2
5
1 2 3 4 5
2 3 4 5 1
2
1 6
6 1
```

可见，我们使用了一次操作使 $4$ 个数排序成功了，而将第五个数暂时存到了第一个数的位置。在下一次操作时将第一个数换到上一次操作的最后一个数所要到达的位置上，而完成排序。于是我们得到：当环内单元个数大于 $5$ 时，每次操作能排序成功 $4$ 个数。

然而如何使得操作次数最少呢？我原本以为从第 $1$ 个数到最后一个数寻找未排序成功的数然后同步找环和输出就行了，却忽略了一个点。当你把一个环拆成两次排序时，每次操作都浪费了一个排列的数（例如上面的例子，$6$ 个数调换了 $7$ 次某一数字的位置）。

整理可以得到的更多结论。

1. 由于排列 $4$ 个数时仅剩下了一个空间，无法再起到任何排序的功能。

2. 环内单位超过 $5$ 时（由前一个结论综合可得大于等于 $4$ 个单位时），必定需要使用一个单独的操作来细化这个环。所以遇到这种情况时不妨直接将除了 $L$ 的操作直接保存，然后记录 $L$ 的情况。定义 $L$ 为经过数次操作后，剩下的环内单元数小于等于 $3$ 的情况。

3. $2$ 个单元的环尽量先和 $3$ 个单元的环拼在一次操作，这样不会浪费任何操作次数。

4. 仅剩 $3$ 个单元的环时，通过一次操作将一个环排序好，另一个环排好一个数，留下一个两个单元的环情况。

5. 因为仅剩 $3$ 个单元说明已经将 $2$ 个单元的排序完，或者本生没有 $2$ 个单元的环，所以可以将小于等于 $3$ 个单元的环按照单元数从小到大排序，然后分别匹配操作即可。

最后定义一个数组 $ans$ 和一个数 $sum$ 记录操作方式和总操作次数，按题意要求输出，本题大功告成。有很多的细节需要考虑，详见下面的 $\text{AC}$ 代码。

### 代码

```
#include<bits/stdc++.h>
using namespace std;
queue<int>q;//记录需要排序的数
int n,to[100010];
void read(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d",&to[i]);
	}
	for(int i=1;i<=n;i++){
		if(to[i]==i)continue;//已经在最终位置的数无需移动
		q.push(i);
	}
}
int sum,ans[100010][3][6],l[100010];//l记录每次操作单元总数（一般是4和5，不排除仅剩下的2单元或3单元环）
bool vis[100010];//记录已经记录到环中的数的位置
struct node{
	int k[3][4],r;//r记录环单元数
	bool operator<(const node &a)const{
		return r<a.r;
	}
}wk[100010];//wk储存单元数小于等于3的环
int tot;
void work(){
	int fr,id,st;
	int u[3][100010];//u暂时保存初始环的操作
    //u[1][x]为环内第x个数的位置
    //u[2][x]为环内第x个数排序后到达的位置
    //wk和ans记录方式相同
	while(!q.empty()){
		fr=q.front(),id=fr;
		q.pop();st=0;//st记录初始环单元数
		if(vis[fr])continue;
		do{
			st++;
			u[1][st]=id,u[2][st]=to[id];
			vis[to[id]]=1,id=to[id];
		}while(id!=fr);//循环搜索环内单元的位置和要到达的位置知道回到环内第一个单元
		int ck=0;//ck记录已经操作到环的单元数
		while(st-ck>=4){代表重复操作到环内单元满足wk数组要求
			sum++;
			if(st-ck<=5){//5以内直接照常存
				l[sum]=st-ck;
				for(int i=1;ck<=st;i++){
					ans[sum][1][i]=u[1][++ck];
					ans[sum][2][i]=u[2][ck];
				}
			}else{//单元数多于5仅照搬前4个单元，最后1个位置特殊赋值
				l[sum]=5;
				for(int i=1;i<=4;i++){
					ans[sum][1][i]=u[1][++ck];
					ans[sum][2][i]=u[2][ck];
				}
				ans[sum][1][5]=u[1][ck+1],ans[sum][2][5]=u[2][st];//原环的第5个单元放到第1个单元的位置
				u[1][ck+1]=ans[sum][1][1];//然后将环的第5个单元位置改为环内第1个单元的位置（下一次从第5个单元开始操作）
			}
		}
		if(st<=ck)continue;//特判环内单元个数小于1时不再对wk进行操作
		wk[++tot].r=st-ck;//往wk中存单元数小于等于3的环
		for(int i=1;i<=wk[tot].r;i++){
			wk[tot].k[1][i]=u[1][++ck];
			wk[tot].k[2][i]=u[2][ck];
		}
	}
}
void spc(){//拼接单元数小于等于3的环 
	sort(wk+1,wk+tot+1);//先按照单位数从小到大排序
	int h=1,t=tot;//h=head，代表从小开始拼接到的位置，t=tail，代表从大开始拼接到的位置
    //下面懒得写“单元”两个字了
	while(h<=t){
		sum++;
		if(h==t){//仅剩1个环了
			l[sum]=wk[h].r;
			for(int i=1;i<=wk[h].r;i++){
				ans[sum][1][i]=wk[h].k[1][i];
				ans[sum][2][i]=wk[h].k[2][i];
			}
			break;
		}else if(wk[h].r+wk[t].r<=5){//2和3拼或2和2拼（当2和2拼时代表3的已经拼完了）
			l[sum]=wk[h].r+wk[t].r;
			for(int i=1;i<=wk[h].r;i++){
				ans[sum][1][i]=wk[h].k[1][i];
				ans[sum][2][i]=wk[h].k[2][i];
			}
			for(int i=1;i<=wk[t].r;i++){
				ans[sum][1][wk[h].r+i]=wk[t].k[1][i];
				ans[sum][2][wk[h].r+i]=wk[t].k[2][i];
			}
			h++,t--;//拼从小到大的下一个和从大到小的下一个
		}else{
			l[sum]=5;
			for(int i=1;i<=wk[h].r;i++){
				ans[sum][1][i]=wk[h].k[1][i];
				ans[sum][2][i]=wk[h].k[2][i];
			}//特殊赋值，类似于对于初始环的操作
			ans[sum][1][wk[h].r+1]=wk[t].k[1][1];
			ans[sum][2][wk[h].r+1]=wk[t].k[2][1];
			ans[sum][1][wk[h].r+2]=wk[t].k[1][2];
			ans[sum][2][wk[h].r+2]=wk[t].k[1][1];
			wk[h].r=2;
			wk[h].k[1][1]=wk[t].k[1][1];
			wk[h].k[2][1]=wk[t].k[2][2];
			wk[h].k[1][2]=wk[t].k[1][3];
			wk[h].k[2][2]=wk[t].k[2][3];
			t--;//因为将剩下的2存在了h的位置，所以仅从大到小的找下一个
		}
	}
}
void write(){//输出 
	printf("%d\n",sum);
	for(int i=1;i<=sum;i++){
		if(l[i]<=0)continue;
		printf("%d\n",l[i]);
		for(int j=1;j<l[i];j++){
			printf("%d ",ans[i][1][j]);
		}
		printf("%d\n",ans[i][1][l[i]]);
		for(int j=1;j<l[i];j++){
			printf("%d ",ans[i][2][j]);
		}
		printf("%d",ans[i][2][l[i]]);
		if(i<sum)printf("\n");//原来以为CF评测不会忽略行末空格和文末换行（调了2天，什么玄学东西我都试过）
	}
}
int main(){
	read();//分步进行，好找错误的点
	work();
	spc();
	write();
	return 0;
}
```

---

### 题解 2：题解：CF91D Grocer's Problem

- 作者：Shellchen（UID 935896）
- 发布时间：2026-10-14 20:37
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rnvno079

duel 随到的远古史题。

一个排列可以表示为若干个环（具体地，$i$ 的后继是 $p_i$，可以发现一定是若干个环）。那么一次操作相当于：

- 将一个环的长度减少至多 $4$。具体操作是 $(e,a,b,c,d)\to(a,b,c,d,e)$。
- 将两个环的长度其中一个减少至多 $2$，另一个减少至多 $1$。具体操作是 $(c,a,b,e,d)\to(a,b,c,d,e)$。

那么模拟过程，先把长度大于 $4$ 的环不断减少 $4$，之后按照环长操作。

对于长度为 $4$ 的环，一次令其长度减 $3$ 显然不劣，也是直接操作。

对于长度为 $3$ 的环，尽量先和长度为 $2$ 的环并在一起，不行的话就和长度为 $3$ 的环拼，再不行就单独操作。长度为 $2$ 的也是尽量拼即可。

复杂度线性。代码是大粪。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
// #define int long long
#define ui unsigned int
#define i128 __int128_t
#define u128 __uint128_t
#define i16 short
#define u16 unsigned i16
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#ifdef int
#define i32 signed
#define u32 unsigned
#define inf 1e18
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#else
#define ll long long
#define ull unsigned ll
#define inf 1e9
#define infl 1e18
#define popc(x) __builtin_popcount(x)
#define ctz(x) __builtin_ctz(x)
#define clz(x) __builtin_clz(x)
#define popcl(x) __builtin_popcountll(x)
#define ctzl(x) __builtin_ctzll(x)
#define clzl(x) __builtin_clzll(x)
#define pll pair<ll,ll>
#endif
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define sin(x) sinl(x)
#define cos(x) cosl(x)
#define tan(x) tanl(x)
#define push emplace
#define pb emplace_back
#define pf emplace_front
#define ppb pop_back
#define ppf pop_front
const int N=4e6+10,mod=999999893;
int p[N];
bool vis[N];
vector<int>f[N];
int cnt;
struct cz
{
	int x;
	int a[5],b[5];
	cz(int _x,vector<int>_a,vector<int>_b)
	{
		x=_x;
		for(int i=0;i<x;i++) a[i]=_a[i],b[i]=_b[i];
	}
	void print()
	{
		cout<<x<<'\n';
		for(int i=0;i<x;i++) cout<<a[i]<<" \n"[i==x-1];
		for(int i=0;i<x;i++) cout<<b[i]<<" \n"[i==x-1];
	}
};
vector<cz>vec;
void ff(int i)
{
	int d=f[i].back();f[i].ppb();
	int c=f[i].back();f[i].ppb();
	int b=f[i].back();f[i].ppb();
	int a=f[i].back();f[i].ppb();
	int qwq=f[i].back();
	vec.pb(5,vector<int>{qwq,a,b,c,d},vector<int>{a,b,c,d,qwq});
}
vector<pair<pii,int>>v3;
vector<pii>v2;
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n;
	cin>>n;
	for(int i=1;i<=n;i++) cin>>p[i];
	for(int i=1;i<=n;i++) if(!vis[i])
	{
		f[++cnt].pb(i),vis[i]=1;
		int j=p[i];
		while(j!=i) f[cnt].pb(j),vis[j]=1,j=p[j];
	}
	for(int i=1;i<=cnt;i++)
	{
		while(f[i].size()>4) ff(i);
		if(f[i].size()==4) vec.pb(4,vector<int>{f[i][3],f[i][0],f[i][1],f[i][2]},vector<int>{f[i][0],f[i][1],f[i][2],f[i][3]});
		if(f[i].size()==3) v3.pb(pii(f[i][0],f[i][1]),f[i][2]);
		if(f[i].size()==2) v2.pb(f[i][0],f[i][1]);
	}
	while(v3.size())
	{
		if(v2.size())
		{
			auto p=v3.back();v3.ppb();
			auto q=v2.back();v2.ppb();
			vec.pb(5,vector<int>{p.fi.se,p.se,p.fi.fi,q.fi,q.se},vector<int>{p.se,p.fi.fi,p.fi.se,q.se,q.fi});
		}
		else if(v3.size()>1)
		{
			auto p=v3.back();v3.ppb();
			auto q=v3.back();v3.ppb();
			vec.pb(5,vector<int>{p.fi.se,p.se,p.fi.fi,q.fi.fi,q.fi.se},vector<int>{p.se,p.fi.fi,p.fi.se,q.fi.se,q.fi.fi});
			v2.pb(q.fi.fi,q.se);
		}
		else
		{
			auto p=v3.back();v3.ppb();
			vec.pb(3,vector<int>{p.fi.se,p.se,p.fi.fi},vector<int>{p.se,p.fi.fi,p.fi.se});
		}
	}
	while(v2.size())
	{
		if(v2.size()>1)
		{
			auto p=v2.back();v2.ppb();
			auto q=v2.back();v2.ppb();
			vec.pb(4,vector<int>{p.fi,p.se,q.fi,q.se},vector<int>{p.se,p.fi,q.se,q.fi});
		}
		else
		{
			auto p=v2.back();v2.ppb();
			vec.pb(2,vector<int>{p.fi,p.se},vector<int>{p.se,p.fi});
		}
	}
	cout<<vec.size()<<'\n';
	for(auto v:vec) v.print();
	return 0;
}
```
:::

---

### 题解 3：题解：CF91D Grocer's Problem

- 作者：Nodellaspkl（UID 636358）
- 发布时间：2026-10-14 22:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zfivu842

## $\text{Statement}$

给定一个排列 $p$，定义一次操作为选取不超过 $5$ 个数，然后让它们按排序后的顺序放回排列。例如，$[1,5,7,2,3,6,4]\to[1,2,7,3,5,6,4]$（选中 $1,7,2,3,6$）。

求解对于指定排列 $p$，需要使用多少次操作使 $p$ 有序。

## $\text{Solution}$

首先注意到通过建边 $i\to p_i$，排列可以变为若干个环，则对于每个操作，有两种情况：
1. 消除 $1/2$ 个长度之和不超过 $5$ 的环。
2. 消除一个环中被操作的数 $-1$ 个点。

那么，首先对于所有大于 $5$ 的环我们都需要若干次 $2$ 型操作来将其降到 $5$ 以下。

然后，对于若干个剩下的环：
1. 环长为 $1$ 时不用管，该元素已经在正确的位置上了。
2. 环长为 $2$ 或 $3$ 时，尽可能贪心的匹配 $2$ 和 $3$。剩下的每个 $3$ 需要一次操作，每两个 $2$ 需要一次操作。
3. 环长为 $4$ 时，无论如何都需要一次操作。

那么这题就做完了。

---

### 题解 4：题解：CF91D Grocer's Problem

- 作者：alexdai（UID 388891）
- 发布时间：2025-12-23 16:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gam7cs6f

#### 闲话
打 duel 时遇到的题目，挺好玩的，所以写一篇题解纪念一下。

### 题面翻译

给定长度为 $n$ 的排列 $p$。

每次操作规则如下：
- 选则**至多** $5$ 个下标记作 $i_1,i_2,i_3,i_4,i_5$。
- 将 $p_{i_1},p_{i_2},p_{i_3},p_{i_4},p_{i_5}$ 按照任意顺序重排
> 例子 $p=(1,2,3,4,5)$ 操作后可以得到  $p_{new}=(5,4,1,2,3)$，得不到 $p_{new}=(5,5,1,2,3)$ 或 $p_{new}=(6,7,8,9,10)$。

最后希望使得 $p=(1,2,3,...,n)$，且操作次最少。问最少的操作次数，并给出构造。

### 解题思路

~~注意到 $p$ 是个排列~~，将 $p$ 转化为一张图（经典 trick ）。

转化方式：$\forall i \mid i \in \N^+ \land i \leq n$ 是图上的一个点，让 **$p_i$ 往 $i$** 连接一条**有向边**

这个图有什么性质呢？很容易注意到每个点的出度与入度相等，且都是 $1$。

等等，这个图好像是一堆**互不相交的环拼接成的**！

然后开始手玩数据，比如说 $n=6,p=(2,3,4,5,6,1)$。

比如说选 $i = (1,2,3,4,5)$，$p$ 最好变成 $(6,2,3,4,5,1)$，即让尽可能多的点到达对应位置。

又比如说$n=5,p=(2,3,4,5,1)$，选 $i =(1,2,3,4,5)$，直接成功。

多次手玩后，我们大胆猜测：
- 一次操作对于大小大于 $5$ 的环最多能使 $4$ 个点归位
- 对与小于 $5$ 的环，可以直接还原。
  - 但如果有两个环一个为 $3$，一个为 $2$，可以一起还原。
  - 若有大小为 $3$的环大于两个，且没有大小为 $2$的环，可以先还原一个环，并让另一个环的大小减一。

做完了吗？做完了！


### 思路感性理解+感性“证明”
1. 对于一个已经归位的点，以后肯定不会在动了。
2. 对于一个大小大于 $5$ 的环，每次操作等价于选出环上的 $5$ 个点，错位一下（手玩可知）；且代价至少要这么多。
3. 一个大环拼一个小环，若两个环都没有完全还原一定是不优的，这样会多浪费一个位置。

这道题就被我们做完了！附上代码与
[提交记录](https://codeforces.com/contest/91/submission/354662756)。
```cpp
#include<bits/stdc++.h>
#define pii pair<int,int>
#define fi first
#define sc second
#define pb push_back
using namespace std;

const int N=100000+10;
int n,a[N],vis[N],cc;
vector<pii>vc[N];

struct NODE{
    int cnt,x[5],y[5];
    inline void print(){
        cout<<cnt<<'\n';
        for(int i=0;i<cnt;i++)cout<<x[i]<<" \n"[i==cnt-1];
        for(int i=0;i<cnt;i++)cout<<y[i]<<" \n"[i==cnt-1];
    }
};vector<NODE>ans;

int op;

void solve(int u){//大于5的环，拆后5个数
    NODE tmp;tmp.cnt=5;
    for(int i=vc[u].size()-5,j=0;i<vc[u].size();i++,j++){
        tmp.x[j]=vc[u][i].fi;tmp.y[j]=vc[u][i].sc;
    }tmp.y[4]=vc[u][vc[u].size()-5].fi;
    pii t=pii(tmp.y[4],vc[u][vc[u].size()-1].sc);
    for(int i=0;i<5;i++)vc[u].pop_back();
    vc[u].pb(t);
    ans.pb(tmp);
}
void solve2(int u){//小于等于5的环，直接还原
    NODE tmp;tmp.cnt=vc[u].size();
    for(int i=0;i<tmp.cnt;i++){
        tmp.x[i]=vc[u][i].fi,tmp.y[i]=vc[u][i].sc;
    }ans.pb(tmp);
}

vector<int>c3,c2;

void solve3(int u,int v){//3+2/2+2的环一起还原，3+3环先还原一个，另一个变成2
    NODE tmp;
    if(vc[u].size()+vc[v].size()<=5){
        tmp.cnt=vc[u].size()+vc[v].size();
        for(int i=0;i<vc[u].size();i++){
            tmp.x[i]=vc[u][i].fi;tmp.y[i]=vc[u][i].sc;
        }
        for(int i=0,j=vc[u].size();i<vc[v].size();i++,j++){
            tmp.x[j]=vc[v][i].fi,tmp.y[j]=vc[v][i].sc;
        }
        vc[u].clear(),vc[v].clear();
    }else{
        tmp.cnt=5;
        for(int i=0;i<vc[u].size();i++){
            tmp.x[i]=vc[u][i].fi;tmp.y[i]=vc[u][i].sc;
        }vc[u].clear();
        tmp.x[3]=vc[v][1].fi,tmp.y[3]=vc[v][1].sc;
        tmp.x[4]=vc[v][2].fi,tmp.y[4]=vc[v][1].fi;
        pii t=pii(vc[v][0].sc,vc[v][0].fi);
        vc[v].pop_back();vc[v][vc[v].size()-1]=t;
    }ans.pb(tmp);
}

signed main(){
    cin>>n;for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=1;i<=n;i++){//找环
        if(vis[i])continue;
        vc[++cc].pb(pii(i,a[i]));vis[i]=1;
        for(int j=a[i];j!=i;j=a[j])vc[cc].pb(pii(j,a[j])),vis[j]=1;
    }
    for(int i=1;i<=cc;i++){
        if(vc[i].size()==1)continue;
        while(vc[i].size()>5)solve(i);//大小大于5，暴力删除
        if(vc[i].size()>=4){solve2(i);continue;}//只能直接还原
        if(vc[i].size()==3)c3.pb(i);
        else c2.pb(i);//剩下的不是3就是2
    }
    while(c3.size()){//有大小为2/3的环
        if(c2.size()){
            solve3(c3[c3.size()-1],c2[c2.size()-1]);
            c3.pop_back(),c2.pop_back();continue;
        }
        if(c3.size()>=2){
            int u=c3[c3.size()-1];c3.pop_back();
            int v=c3[c3.size()-1];c3.pop_back();
            solve3(u,v);c2.pb(v);continue;
        }
        solve2(c3[c3.size()-1]);c3.pop_back();
    }
    while(c2.size()){//只剩大小为2的环
        if(c2.size()>=2){
            int u=c2[c2.size()-1];c2.pop_back();
            int v=c2[c2.size()-1];c2.pop_back();
            solve3(u,v);continue;
        }
        solve2(c2[c2.size()-1]);c2.pop_back();
    }
    cout<<ans.size()<<'\n';for(auto i:ans)i.print();
    return 0;
}
```

---

