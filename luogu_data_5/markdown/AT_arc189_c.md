# AT_arc189_c [ARC189C] Balls and Boxes

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc189_c

## 题目描述

有 $N$ 个箱子，对应编号 $i = 1, 2, \ldots, N$。每个箱子中，编号为 $i$ 的箱子包含 $A_i$ 个红球和 $B_i$ 个蓝球。

另外，给定两个排列 $P = (P_1, P_2, \ldots, P_N)$ 和 $Q = (Q_1, Q_2, \ldots, Q_N)$，它们都是数列 $(1, 2, \ldots, N)$ 的不同排列组合。

高桥君可以任意次（包括零次）执行以下操作：

1. 选择一个箱子 $i$，满足 $1 \leq i \leq N$，将其中所有的球拿出来。
2. 把手中所有的红球放入第 $P_i$ 个箱子。
3. 把手中所有的蓝球放入第 $Q_i$ 个箱子。

高桥君的目标是使得在第 $X$ 个箱子以外的所有箱子中都没有球。请判断能否通过上述操作实现这个目标，如果可以，请给出实现这个目标所需的最小操作次数；如果不可能，则输出 `-1`。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $X$
> 
> $A_1$ $A_2$ $\ldots$ $A_N$
> 
> $B_1$ $B_2$ $\ldots$ $B_N$
> 
> $P_1$ $P_2$ $\ldots$ $P_N$
>
> $Q_1$ $Q_2$ $\ldots$ $Q_N$

## 输出格式

如果无法实现目标，即在第 $X$ 个箱子以外的所有箱子中都没有球，输出 `-1`；否则输出实现目标所需的最小操作次数。

## 样例

### 样例输入 #1

```text
5 3
0 1 0 1 0
0 0 1 0 1
4 1 2 3 5
3 4 5 2 1
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
5 3
0 0 0 0 0
0 0 0 0 0
4 1 2 3 5
3 4 5 2 1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
2 2
1 1
1 1
1 2
1 2
```

### 样例输出 #3

```text
-1
```

### 样例输入 #4

```text
10 10
0 0 0 0 0 0 1 0 1 0
0 0 0 0 1 1 0 0 1 0
1 4 9 5 8 2 3 6 10 7
7 4 9 10 6 3 1 2 8 5
```

### 样例输出 #4

```text
8
```

## 提示

## 数据范围

- $2 \leq N \leq 2 \times 10^5$
- $0 \leq A_i, B_i \leq 1$
- $1 \leq P_i, Q_i \leq N$
- $P, Q$ 均为 $(1, 2, \ldots, N)$ 的排列
- $1 \leq X \leq N$
- 输入数据全部为整数

## 例子与解释

- 在样例 1 中，初始时箱子内的红球和蓝球数量分别为 $A = (0, 1, 0, 1, 0), B = (0, 0, 1, 0, 1)$。通过以下步骤：
  - 操作第 5 个箱子后，变为 $A = (0, 1, 0, 1, 0), B = (1, 0, 1, 0, 0)$。
  - 操作第 2 个箱子后，变为 $A = (1, 0, 0, 1, 0), B = (1, 0, 1, 0, 0)$。
  - 操作第 1 个箱子后，变为 $A = (0, 0, 0, 2, 0), B = (0, 0, 2, 0, 0)$。
  - 操作第 4 个箱子后，变为 $A = (0, 0, 2, 0, 0), B = (0, 0, 2, 0, 0)$。

通过以上 4 次操作实现了目标。

- 在样例 2 中，所有箱子起始时本身就均为空，因此无需任何操作即可达到目标状态，输出为 0。

- 在样例 3 中，无论怎样操作，都无法使 $X = 2$ 以外的箱子为空。

 **本翻译由 AI 自动生成**

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：xxseven（UID 988025）
- 发布时间：2024-12-09 09:28
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/hcmdf4xs

先考虑只有红球的情况。

此时，对盒子 $i$ 进行操作等价于把盒子 $i$ 中的红球移至盒子 $p_i$。

我们用图上的边来描述这种移动关系，因为所有点的入度和出度均为 $1$，所以最后的图形成多个环。显然，只有 $X$ 所在的环需要考虑，其他环若存在球则必然无解。

又因为对盒子 $X$ 的操作显然不优，我们把这条边断开，有用的移动关系形成一条链。

那么对于一种颜色的情况，只需要从链上最深的有球的节点传到上面即可。

扩展到两种颜色，对这两种颜色都存在一个必须执行的操作序列。问题转化为给你两个元素各不重复的序列，找到最短的序列使得两个序列均为它的子序列。

这个问题很简单，两个序列总长减去它们的 $\operatorname{LCS}$ 长度即为答案。

> 感性理解：  
> 考虑两个串的匹配进度，一般情况下每增加一个数会令其中一个序列匹配一位，而当两个串下一位相同时可以都匹配一位。    
> 这相当于取出两个序列的一个公共子序列，每一个在公共子序列上的数会为我们节省一位。

由于每个序列内元素各不重复，使用 [P1439 【模板】最长公共子序列](https://www.luogu.com.cn/problem/P1439)中的方法求解即可。

[AC Link](https://atcoder.jp/contests/arc189/submissions/60592383).

希望这篇题解能够帮到你！

---

### 题解 2：ARC189C Balls and Boxes

- 作者：Iniaugoty（UID 768612）
- 发布时间：2024-12-11 22:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zv9chnxg

### [ARC189C Balls and Boxes](/problem/AT_arc189_c)

直觉上 $i \to p _ i$ 先建个图，得到一堆环。

如果在 $x$ 的环之外，有一个 $i$ 使 $a _ i = 1$，它无论如何也转移不到 $x$ 上，此时无解。

否则，可以看作整个图是一个大环。

最优策略相当于，从 $x$ 后面把环断掉，然后从第一个 $a _ i = 1$ 的 $i$ 开始，一路传递到 $x$。这构成了一个操作序列，相对顺序是不能够改变的。

那再 $i \to q _ i$ 建个图，做跟上面一模一样的东西。

于是得到了两个操作序列。

需要求出一个新的序列，使得两个序列都是新序列子序列，并使这个新序列长度最小。

显然让两个序列共同占有的越多越好，即共用一个最长公共子序列。

$O(n \log n)$ 求最长公共子序列即可，[代码](https://atcoder.jp/contests/arc189/submissions/60646853)。

---

### 题解 3：题解：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-10-13 17:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/01b6mwxg

其实这题不难，但是我想的时候不知道怎么的忘记了排列建图是若干个置换环，整成了基环树，然后推了些结论不会问 AI 发现是 NP-hard 的。\
考虑分别对 $P,Q$ 建出置换环图，显然若除 $X$ 所在环其它环还有球，那无解。\
然后考虑如何操作最优，首先肯定是从 $X$ 前一个元素（有球）一直操作到 $X$，这样分别得到了操作序列 $op1,op2$。\
然后考虑如何利用同时操作减少次数，首先基本次数是 $|op1|+|op2|$，我们只能对相同元素扣除次数，显然这是最长公共子序列，这里采用的是线段树做法，因为逻辑比较直观，复杂度 $O(n\log n)$。
```cpp
#include<bits/stdc++.h>
#define mid (l+(r-l)/2)
using namespace std;
const int N=2e5+50;
int tg[N*4];
void change(int x,int l,int r,int pos,int val){
	tg[x]=max(tg[x],val);
	if(l!=r&&pos<=mid)change(x*2,l,mid,pos,val);
	if(l!=r&&pos>mid)change(x*2+1,mid+1,r,pos,val);
}
int query(int x,int l,int r,int L,int R){
	if(l>R||L>r)return 0;
	if(L<=l&&r<=R)return tg[x];
	return max(query(x*2,l,mid,L,R),query(x*2+1,mid+1,r,L,R));
} 
int n,m,a[N],b[N],tr[N],p[N],q[N];
int fap[N],faq[N];
int B[N],ans,lb,f[N];
int find(int x,int*arr){
	if(x==arr[x])return x;
	return arr[x]=find(arr[x],arr);
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
	}
	for(int i=1;i<=n;i++){
		scanf("%d",&b[i]);
	}
	for(int i=1;i<=n;i++){
		scanf("%d",&p[i]);
	}
	for(int i=1;i<=n;i++){
		scanf("%d",&q[i]);
	}
	for(int i=1;i<=n;i++){
		faq[i]=fap[i]=i;
	}
	for(int i=1;i<=n;i++){
		fap[find(p[i],fap)]=find(i,fap);
		faq[find(q[i],faq)]=find(i,faq);
	}
	for(int i=1;i<=n;i++){
		if(a[i]&&find(i,fap)!=find(m,fap)){
			printf("-1");
			return 0;
		}
		if(b[i]&&find(i,faq)!=find(m,faq)){
			printf("-1");
			return 0;
		}
	}
	for(int i=p[m];i!=m;i=p[i]){
		if(a[i]==0&&ans==0)continue;
		tr[i]=++ans;
	}
	int lenB=0;
	for(int i=q[m];i!=m;i=q[i]){
		if(b[i]==0&&lenB==0)continue;
		ans++,lenB++;
		if(tr[i]!=0)B[++lb]=tr[i];
	}
	for(int i=1;i<=lb;i++){
		f[i]=query(1,1,n,1,B[i]-1)+1;
		change(1,1,n,B[i],f[i]);
	}
	printf("%d",ans-tg[1]);
}
```

---

### 题解 4：题解：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：wjyppm1403（UID 578829）
- 发布时间：2025-11-18 15:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jhs8bbrr

双元限制首先尽可能的拆开去想，然后再去合并起来。

那么尝试将红球和篮球由于基本上是独立的，我们可以考虑拆开去想。

容易发现可以将这个球的转移用图论建边来进行表示，令 $u\to v$ 表示将 $u$ 盒子中的球可以转移到 $v$ 中。那么原题目就是 $i\to p_{i}$。由于 $p$ 是一个排列那么就会形成置换环，显然题目有解当且仅当这么连边只存在一个环，环上包含 $1\sim n$ 的所有点。

考虑断环为链，以 $X$ 为起点，$X$ 的上一个元素为终点，那么对于一种颜色的情况，只需要从链上最深的有球的节点传到上面即可。容易用反证法证明最优。

现在我们有了红篮球分别的操作序列，考虑结合起来，注意到我们拿取的操作是把一个盒子中的红篮球全部都拿出来，那么这样容易分讨出两个操作的拿去状态：

- 只拿红球。
- 只拿篮球。
- 两个都拿。

显然两个都拿当且仅当操作序列上对应操作位置一致，那么显然我们尽可能尝试两个都拿的操作，那么问题转化为在两个序列上求解对应数相同，最长的子序列，翻译成人话叫做最长公共子序列，$O(n\log n)$ 求解即可。

[代码](https://atcoder.jp/contests/arc189/submissions/71047742)

---

### 题解 5：题解：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：E_fang（UID 1386739）
- 发布时间：2025-07-14 15:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/txcblg02

# arc189_c Balls and Boxes

## 题意

给定 $n$ 个位置，第 $i$ 个位置有 $a_i$ 个红球和 $b_i$ 个蓝球。

再给定整数 $x$ 和长度为 $n$ 的排列 $p,q$。

可以进行如下操作任意次：

- 选择一个位置 $i$。

- 将 $i$ 位置的所有红球放到位置 $p_i$。

- 将 $i$ 位置的所有蓝球放到位置 $q_i$。

问能否把所有球都放到位置 $x$，如果能，输出最小操作次数。
如果不能，输出 `-1`。

## 题解

知识点：动态规划。

将 $i$ 向 $p_i$ 连有向边，就得到了红球的路径图。

同理，将 $i$ 向 $q_i$ 连有向边，就得到了蓝球的路径图。

由于是排列，所以得到的图是若干个环。

容易发现，有解当且仅当所有篮球和红球都在 $x$ 所在的那个环。

从 $u$ 开始，跳 $p_u$ 碰到的第一个 $a_u=1$ 的位置，这是离 $u$ 最远的红球，所以红球的路径就是从这个位置一直跳 $p_u$ 跳到 $u$ 组成的序列去掉 $u$，设长度为 $l_1$。

蓝球的处理同理，设长度为 $l_2$。

与注意到一次操作是同时将蓝球红球同时拿出去的，要使得操作次数尽可能少，就要让蓝球红球一同操作的位置尽可能多，也就是两类球路径序列的 LCS（最长公共子序列），记为 $res$，则答案为 $l_1+l_2-res$。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define rep(i,l,r) for(int i=(l);i<=(r);++i)
#define per(i,l,r) for(int i=(r);i>=(l);--i)
#define pr pair<int,int>
#define fi first
#define se second
#define pb push_back
#define all(x) (x).begin(),(x).end()
#define sz(x) (x).size()
#define bg(x) (x).begin()
#define ed(x) (x).end()

#define N 202506
// #define int long long

int n,p[N],q[N],s,f[N];
bool a[N],b[N];
int l1,l2,a1[N],a2[N];

inline bool chk(){
    int sa=accumulate(a+1,a+1+n,0),res;
    int sb=accumulate(b+1,b+1+n,0),u;

    u=s;
    res=0;
    do{
        res+=a[u];
        u=p[u];
    }while(u!=s);

    if(res!=sa){
        return 0;
    }

    u=s;
    res=0;
    do{
        res+=b[u];
        u=q[u];
    }while(u!=s);

    if(res!=sb){
        return 0;
    }

    return 1;
}

struct bit{
    #define lb(x) (x&-x)
    int tr[N];

    inline void upd(int k,int d){
        while(k<=n){
            tr[k]=max(tr[k],d);
            k+=lb(k);
        }
    }

    inline int ask(int k){
        int ans=0;

        while(k){
            ans=max(ans,tr[k]);
            k-=lb(k);
        }

        return ans;
    }
}t;

signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);

    cin>>n>>s;

    rep(i,1,n){
        cin>>a[i];
    }
    rep(i,1,n){
        cin>>b[i];
    }

    rep(i,1,n){
        cin>>p[i];
    }
    rep(i,1,n){
        cin>>q[i];
    }

    if(!chk()){
        cout<<"-1";
        return 0;
    }

    int u;
    bool suc;

    u=p[s];
    suc=0;
    while(u!=s){
        if(a[u]){
            suc=1;
        }

        if(suc){
            a1[++l1]=u;
        }

        u=p[u];
    }

    u=q[s];
    suc=0;
    while(u!=s){
        if(b[u]){
            suc=1;
        }

        if(suc){
            a2[++l2]=u;
        }

        u=q[u];
    }

    int ans=l1+l2;

    rep(i,1,l1){
        f[a1[i]]=i;
    }

    rep(i,1,l2){
        if(!f[a2[i]]){
            continue;
        }

        int res=t.ask(f[a2[i]])+1;
        t.upd(f[a2[i]],res);
    }

    cout<<ans-t.ask(n);

    return 0;
}
```

---

### 题解 6：题解：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：Richard_Whr（UID 525375）
- 发布时间：2024-12-11 18:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/74ubxkz7

如果只有一种球，那么很容易想到建图：$i \rightarrow p_i$。

由于是排列因此一定是若干个环，如果除了 $X$ 所在的环之外还有那肯定无解。

显然 $X$ 不会给到别人，在这里断开，找到第一个有球的位置开始一直传给 $X$ 就是最优解。

如果有两种球，我们可以先分开考虑，一定是两条有向链在传递。

最差最差我们可以先不管另一条链，先做完一条链再做下一条。

但实际上如果两个有一个子序列是相同的话，我们可以按照这个子序列的顺序将两个序列划分为若干阶段，并行相同的阶段并在子序列的位置减少一次开销。

因此最终的结论是两端序列的总长减去公共子序列部分。

排列最长公共子序列可以转成 LIS 做。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;
int p[N],q[N],pos[N];
int a[N],b[N];
int sa,sb;
int n,P;
vector<int> A,B;
int tr[N];
int lowbit(int x)
{
	return x&-x;
}
void add(int x,int c)
{
	for(int i=x;i<=n;i+=lowbit(i)) tr[i]=max(tr[i],c);
}
int sum(int x)
{
	int res=0;
	for(int i=x;i;i-=lowbit(i)) res=max(res,tr[i]);
	return res;
}

signed main()
{
	cin>>n>>P;
	for(int i=1;i<=n;i++) cin>>a[i],sa+=a[i];
	for(int i=1;i<=n;i++) cin>>b[i],sb+=b[i];
	for(int i=1;i<=n;i++) cin>>p[i];
	for(int i=1;i<=n;i++) cin>>q[i];
	
	if(!sa && !sb) cout<<"0\n",exit(0);
	
	int u=P;
	do
	{
		if(u!=P) A.push_back(u);
		sa-=a[u];
		u=p[u];
	}while(u!=P);
	do
	{
		if(u!=P) B.push_back(u);
		sb-=b[u];
		u=q[u];
	}while(u!=P);
	
	reverse(A.begin(),A.end()),reverse(B.begin(),B.end());
	while(A.size() && !a[A.back()]) A.pop_back();
	while(B.size() && !b[B.back()]) B.pop_back();
	
	if(sa||sb) cout<<"-1",exit(0);
	for(int i=0;i<A.size();i++) pos[A[i]]=i+1;
	for(int i=0;i<B.size();i++) B[i]=pos[B[i]];
	int res=0;
	for(int i=0;i<B.size();i++)
	{
		if(!B[i]) continue;
		int f=sum(B[i])+1;
		add(B[i],f);
		res=max(res,f);
	}
	cout<<A.size()+B.size()-res<<"\n";
	
	return 0; 
}
```

---

### 题解 7：题解：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：KMYC（UID 1428495）
- 发布时间：2025-11-17 14:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3i93trzh

红蓝球分开考虑，先考虑红球，将 $i$ 和 $P_i$ 连边。所有有球的盒子必须和 $X$ 号盒子连通，否则无解，这个图是若干个环，只考虑包含 $X$ 号盒子的环，把 $x$ 到 $P_x$ 这条边断掉，就会变成一条链。注意题目中说了 $P$ 和 $Q$ 都是数列 $(1, 2, \ldots, N)$ 的不同排列组合，所以一定是一条链，这条链就是操作序列，蓝球同理，然后题目要求操作次数最小，我们希望两种颜色球可以一起做的次数尽可能多，这个次数就是两个操作序列的最长公共子序列，所以最后答案就是两个操作序列总长减最长公共子序列长度。

---

### 题解 8：题解：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：wangyibo201026（UID 363006）
- 发布时间：2025-09-16 19:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ff5tglvp

考虑为什么 $p, q$ 是排列。

让 $i \to p_i$ 连边，$q$ 同理，由于其是排列所以这是一个环。

由于操作的性质，所有的红球/蓝球只能在其所在盒子的环里不断移动，移动不到环外面去，所以 $x$ 所在环一定包含了所有的红球/蓝球。

你注意到从 $x$ 顺方向第一个不为 $0$ 的盒子 $node$ 开始移动，需要一直转一圈操作到 $x$，比较劣的操作是红球/蓝球都这么操作。

思考减少操作次数的契机在哪里，当两边同时移动到一个位置，并且该结点一样时，只需要移动一次就可以满足两边的需求，这个东西就是两边操作序列的最长公共子序列。相当于我的贡献可以减少这个值。

而不相同元素求最长公共子序列可以通过重标号转化为最长上升子序列，用树状数组容易做到 $O(n \log n)$。

## Code

Code：

```cpp
#include <bits/stdc++.h>
 
using namespace std;

#define int long long
#define fir first
#define sec second
#define mkp make_pair 
#define pb push_back
#define lep( i, l, r ) for ( int i = ( l ); i <= ( r ); ++ i )
#define rep( i, r, l ) for ( int i = ( r ); i >= ( l ); -- i )
 
typedef long long ll;
typedef long double ld;
typedef unsigned long long ull;
typedef pair < int, int > pii;
 
namespace IO{
	const int SIZE=1<<21;
  static char ibuf[SIZE],obuf[SIZE],*iS,*iT,*oS=obuf,*oT=oS+SIZE-1;
  int qr;
  char qu[55],c;
  bool f;
	#define getchar() (IO::iS==IO::iT?(IO::iT=(IO::iS=IO::ibuf)+fread(IO::ibuf,1,IO::SIZE,stdin),(IO::iS==IO::iT?EOF:*IO::iS++)):*IO::iS++)
	#define putchar(x) *IO::oS++=x,IO::oS==IO::oT?flush():0
	#define flush() fwrite(IO::obuf,1,IO::oS-IO::obuf,stdout),IO::oS=IO::obuf
	#define puts(x) IO::Puts(x)
	template<typename T>
    inline void read(T&x){
    	for(f=1,c=getchar();c<48||c>57;c=getchar())f^=c=='-';
    	for(x=0;c<=57&&c>=48;c=getchar()) x=(x<<1)+(x<<3)+(c&15); 
    	x=f?x:-x;
    }
    template<typename T>
    inline void write(T x){
      if(!x) putchar(48); if(x<0) putchar('-'),x=-x;
      while(x) qu[++qr]=x%10^48,x/=10;
      while(qr) putchar(qu[qr--]);
    }
    inline void Puts(const char*s){
    	for(int i=0;s[i];i++)
			putchar(s[i]);
		putchar('\n');
	}
	struct Flusher_{~Flusher_(){flush();}}io_flusher_;
}
using IO::read;
using IO::write;

template < class type > inline void chkmin ( type &x, type y ) { x = ( x <= y ? x : y ); }
template < class type > inline void chkmax ( type &x, type y ) { x = ( x >= y ? x : y ); }

const int N = 5e5 + 5;

int n, x, idx;
int a[N], b[N], p[N], q[N], mp[N], dp[N];
bool vis[N], vis2[N];
vector < int > f[N], g[N], s, t;

void dfs ( int x ) {
  vis[x] = 1;
  for ( int v : f[x] ) {
    if ( !vis[v] ) {
      dfs ( v );
    }
  }
}

void dfs2 ( int x ) {
  vis2[x] = 1;
  for ( int v : g[x] ) {
    if ( !vis2[v] ) {
      dfs2 ( v );
    }
  }
}

int tree[N];

int lowbit ( int x ) {
  return x & -x;
}

void update ( int x, int k ) {
  while ( x <= n ) {
    tree[x] = max ( tree[x], k );
    x += lowbit ( x );
  }
}

int query ( int x ) {
  int res = 0;
  while ( x ) {
    res = max ( res, tree[x] );
    x -= lowbit ( x );
  }
  return res;
}

void Solve () {
  cin >> n >> x;
  for ( int i = 1; i <= n; i ++ ) {
    cin >> a[i];
  }
  for ( int i = 1; i <= n; i ++ ) {
    cin >> b[i];
  }
  for ( int i = 1; i <= n; i ++ ) {
    cin >> p[i];
    f[i].push_back ( p[i] );
  }
  for ( int i = 1; i <= n; i ++ ) {
    cin >> q[i];
    g[i].push_back ( q[i] );
  }
  dfs ( x ), dfs2 ( x );
  for ( int i = 1; i <= n; i ++ ) {
    if ( !vis[i] && a[i] ) {
      cout << -1;
      return ;
    }
    if ( !vis2[i] && b[i] ) {
      cout << -1;
      return ;
    }
  }
  int node = x;
  while ( !a[f[node][0]] && f[node][0] != x ) {
    node = f[node][0];
  }
  while ( f[node][0] != x ) {
    node = f[node][0];
    s.push_back ( node );
  }
  node = x;
  while ( !b[g[node][0]] && g[node][0] != x ) {
    node = g[node][0];
  }
  while ( g[node][0] != x ) {
    node = g[node][0];
    t.push_back ( node );
  }
  for ( int id : s ) {
    if ( !mp[id] ) {
      mp[id] = ++ idx;
    }
  }
  int maxi = 0;
  for ( int i = 0; i < t.size (); i ++ ) {
    if ( mp[t[i]] ) {
      dp[i] = query ( mp[t[i]] - 1 ) + 1;
      update ( mp[t[i]], dp[i] );
      maxi = max ( maxi, dp[i] );
    }
  }
  cout << s.size () + t.size () - maxi;
}

signed main () {
#ifdef judge
  freopen ( "Code.in", "r", stdin );
  freopen ( "Code.out", "w", stdout );
  freopen ( "Code.err", "w", stderr );
#endif
  Solve ();
  return 0;
}
```

---

### 题解 9：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：Jerrywang09（UID 535063）
- 发布时间：2025-01-19 20:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xsleh20u

球沿着排列的指引移动，容易想到建图 $G_1,G_2$，$G_1$ 中连边 ${i,p_i}$，$G_2$ 中连边 ${i,q_i}$。由于排列的性质，图的形状是若干个环。最终球汇聚到 $x$，因此 $x$ 的出边是没有意义的。那么 $x$ 所在的环断掉一条边，成了一条链。

先考虑在这两张图上剥离没有意义的结点。考虑拓扑排序的方式，先把链最外层的没有球的盒子去掉。然后可以判无解：如果在 $x$ 所在的链以外的连通块内还存在有球的盒子，则显然无法将所有球汇聚到 $x$。

考虑如何计算答案。根据拓扑序可以抽出两条链的序列。设两个序列形如 $a_1,a_2,\cdots,a_{n_1}$ 和 $b_1,b_2,\cdots,b_{n_2}$。$a$ 的实际意义是：把盒子 $a_1$ 上的红球向 $a_2$ 移动，把盒子 $a_2$ 上的红球向 $a_3$ 移动……把盒子 $a_{n_1}$ 上的红球向 $x$ 移动。序列 $b$ 同理。为了使答案最小，两个序列应该尽可能多地有“同步操作”，这启发我们想到最长公共子序列。又因为两个序列内都没有重复元素，此问题可以转化为最长上升子序列问题，详见[此模板题](/problem/P1439)。使用二分或树状数组优化即可做到 $O(n\log n)$。最终答案是 $n_1+n_2-\operatorname{lcs}(a, b)$。

```cpp
// [ARC189C] Balls and Boxes
#include <cstdio>
#include <iostream>
#include <vector>
#define ll long long
#define rep(i, s, t) for(int i=s; i<=t; ++i)
#define debug(x) cerr<<#x<<":"<<x<<endl;
#define siz(x) (int)x.size()
const int N=200010;
using namespace std;
char buf[1<<21], *p1=buf, *p2=buf;
#define gc() (p1==p2 && (p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?EOF:*p1++)
inline int read()
{
    int x=0, f=1; char c=gc();
    while(c<'0' || c>'9') c=='-' && (f=-1), c=gc();
    while('0'<=c && c<='9') x=(x<<3)+(x<<1)+c-'0', c=gc();
    return x*f;
}

int n, x, a[N], b[N], p[N], q[N], ord[N];
vector<int> g1[N], g2[N];
inline void add(vector<int> g[], int u, int v) {g[u].push_back(v);}
int deg[N]; bool vis[N];
vector<int> topo(vector<int> g[], int a[])
{
    int q[N], hh=1, tt=0;
    rep(i, 1, n) deg[i]=vis[i]=0;
    rep(u, 1, n) for(int v:g[u]) deg[v]++;
    rep(i, 1, n) if(!deg[i] && !a[i]) q[++tt]=i;
    while(hh<=tt)
    {
        int u=q[hh++]; vis[u]=1;
        for(int v:g[u])
        {
            deg[v]--;
            if(!deg[v] && !a[v]) q[++tt]=v;
        }
    }
    hh=1, tt=0; vector<int> res;
    rep(i, 1, n) if(!deg[i] && !vis[i]) q[++tt]=i;
    while(hh<=tt)
    {
        int u=q[hh++]; vis[u]=1;
        if(u!=x) res.push_back(u);
        for(int v:g[u])
        {
            deg[v]--;
            if(!deg[v]) q[++tt]=v;
        }
    }
    rep(i, 1, n) if(a[i] && !vis[i]) puts("-1"), exit(0);
    return res;
}
int f[N], c[N];
void modify(int x, int y)
{
    for(x++; x<N; x+=x&-x) c[x]=max(c[x], y);
}
int query(int x)
{
    int res=0;
    for(x++; x; x-=x&-x) res=max(res, c[x]);
    return res;
}

int main()
{
#ifdef Jerrywang
    freopen("E:/OI/in.txt", "r", stdin);
#endif
    n=read(), x=read();
    rep(i, 1, n) a[i]=read();
    rep(i, 1, n) b[i]=read();
    rep(i, 1, n)
    {
        p[i]=read();
        if(i!=x) add(g1, i, p[i]);
    }
    rep(i, 1, n)
    {
        q[i]=read();
        if(i!=x) add(g2, i, q[i]);
    }
    auto arr1=topo(g1, a);
    rep(i, 0, siz(arr1)-1) ord[arr1[i]]=i+1;
    auto arr2=topo(g2, b);
    int res=0;
    rep(i, 0, siz(arr2)-1)
    {
        int x=arr2[i];
        if(!ord[x]) continue;
        x=ord[x];
        f[i]=query(x-1)+1;
        res=max(res, f[i]);
        modify(x, f[i]);
    }
    printf("%d", siz(arr1)+siz(arr2)-res);

    return 0;
}
```

---

### 题解 10：题解：AT_arc189_c [ARC189C] Balls and Boxes

- 作者：chord45（UID 548270）
- 发布时间：2024-12-16 16:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x5xg18xb

场上冲了十年没冲出来，赛后补一发题解。

我们不妨将两种颜色分开考虑，这里以红色为例。

我们考虑从 $i$ 向 $p_i$ 连一条有向边，由于 $p$ 是排列，所以连边以后的图是由若干个环组成的，环内点可达，环外点互不可达。不妨设 $X$ 所在的环为 $S$。

显然地，若是存在一个点满足 $i\notin S$ 且 $a_i\neq0$，则必然无解，因为 $i$ 与 $X$ 不可达。反之，所有含有红球的点全在 $S$ 上。我们发现若是从 $X$ 到 $p_X$ 显然不优，所以我们可以把 $S$ 破成一条以 $X$ 结尾的链。

此时我们称链开头的点深度为 $1$，点 $X$ 深度为 $|S|$，则我们只需找到一个深度最小的有红球的点 $i$ 即可，这样 $i\to p_i\to p_{p_i}\to\dots\to X$ 的操作步骤显然是最优的，我们称上述操作序列为 $A$。

同理，我们对蓝球进行类似的操作，处理出操作序列 $B$。此时，最终的答案显然为 $|A|+|B|-|\operatorname{LCS}(A,B)|$，因为能一起操作尽量一起操作。

对于 $\operatorname{LCS}(A,B)$ 的处理，由于 $A$ 与 $B$ 的元素均各不相同，故可以类似 [P1439](https://www.luogu.com.cn/problem/P1439) 进行处理，时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define pb push_back
//char buf[1<<20],*p1,*p2;
//#define gc() (p1==p2&&(p2=(p1=buf)+fread(buf,1,1<<20,stdin),p1==p2)?EOF:*p1++)
#define int long long
#define gc getchar
#define R read()
using namespace std;
int read()
{
	int x=0,f=1;
	char c=gc();
	while(c>'9'||c<'0'){if(c=='-') f=-1;c=gc();}
	while(c>='0'&&c<='9') x=(x<<1)+(x<<3)+c-48,c=gc();
	return x*f;
}
void write(int x,char xx)
{
	static int st[35],top=0;
	if(x<0){x=-x;putchar('-');}
	do
	{
		st[top++]=x%10,x/=10;
	}while(x);
	while(top) putchar(st[--top]+48);
	putchar(xx);
}
#define N 200010
int n,x,a[N],b[N],p[N],q[N],suma,sumb,sa,sb,f[N],pp[N],tot;
vector<int>aa,bb;
#define lb (x&-x)
int s[N];
void add(int x,int y)
{
	while(x<=n) s[x]=max(s[x],y),x+=lb;
}
int que(int x)
{
	int su=0;
	while(x) su=max(su,s[x]),x-=lb;
	return su;
}
int solve(vector<int>a,vector<int>b)
{
	int n=a.size(),m=b.size(),len=0;
	for(int i=0;i<n;i++) pp[a[i]]=i+1;
	for(int i=0,x;i<m;i++) b[i]=pp[b[i]];
	for(int i=0,x;i<m;i++)
	{
		if(!b[i]) continue;
		x=que(b[i])+1,add(b[i],x),len=max(len,x);
	}
	return n+m-len;
}
signed main()
{
	n=R,x=R;
	for(int i=1;i<=n;i++) a[i]=R,sa+=a[i];
	for(int i=1;i<=n;i++) b[i]=R,sb+=b[i];
	for(int i=1;i<=n;i++) p[i]=R;
	for(int i=1;i<=n;i++) q[i]=R;
	int u=x;
	do aa.pb(u),suma+=a[u],u=p[u];
	while(u!=x);
	u=x;
	do bb.pb(u),sumb+=b[u],u=q[u];
	while(u!=x);
	if(suma!=sa||sumb!=sb) return write(-1,'\n'),0;
	reverse(aa.begin(),aa.end()),reverse(bb.begin(),bb.end());
	aa.pop_back(),bb.pop_back();
	while(aa.size()&&!a[aa.back()]) aa.pop_back();
	while(bb.size()&&!b[bb.back()]) bb.pop_back();
	write(solve(aa,bb),'\n');
 	return 0;
}


```

---

