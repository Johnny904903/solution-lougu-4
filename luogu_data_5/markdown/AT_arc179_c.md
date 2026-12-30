# AT_arc179_c [ARC179C] Beware of Overflow

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 二分, 排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc179_c

## 题目描述

[problemUrl]: https://atcoder.jp/contests/arc179/tasks/arc179_c

本题为**交互式问题**（你的程序将与评测系统通过输入输出进行交互）。

给定一个正整数 $N$。

评测系统隐藏了一个正整数 $R$ 以及 $N$ 个整数 $A_1,A_2,\dots,A_N$。这里保证 $|A_i|\leq R$，且 $\left|\displaystyle\sum_{i=1}^{N}A_i\right|\leq R$。

有一个只能写入绝对值不超过 $R$ 的整数的黑板，初始时黑板上没有任何内容。

评测系统会依次将 $A_1,A_2,\dots,A_N$ 按顺序写到黑板上。你需要让黑板上最终只剩下一个值 $\displaystyle\sum_{i=1}^{N}A_i$。

你无法直接得知 $R$ 和 $A_i$ 的值，但你可以与评测系统进行最多 $25000$ 次的如下交互。

对于正整数 $i$，第 $i$ 次写入黑板的整数记为 $X_i$。特别地，对于 $i=1,2,\dots,N$，有 $X_i=A_i$。

每次交互，你可以指定两个不同的正整数 $i,j$，并选择以下操作之一：

- 让评测系统帮你做加法。评测系统会将黑板上的 $X_i,X_j$ 擦除，并新写入 $X_i+X_j$。
  - 要求 $|X_i+X_j|\leq R$。
- 让评测系统帮你做大小比较。评测系统会告诉你 $X_i<X_j$ 是否成立。

但每次交互开始时，$i,j$ 对应的整数必须仍在黑板上。

通过适当的交互操作，在所有交互结束后，使黑板上只剩下一个值 $\displaystyle\sum_{i=1}^{N}A_i$。

$R$ 和 $A_i$ 在程序与评测系统交互前就已确定。

## 输入格式

本题为交互式问题（你的程序将与评测系统通过输入输出进行交互）。

首先，从标准输入读取 $N$。

> $N$

接下来，重复进行交互，直到黑板上只剩下一个值 $\displaystyle\sum_{i=1}^{N}A_i$。

当你需要让评测系统帮你做加法时，按以下格式输出到标准输出，末尾需换行。这里 $i,j$ 是不同的正整数。

> \+ $i$ $j$

评测系统的响应如下格式从标准输入给出：

> $P$

其中 $P$ 为整数，

- 若 $P\geq N+1$，表示 $X_i+X_j$ 的值已写入黑板，并且这是第 $P$ 次写入。
- 若 $P=-1$，表示 $i,j$ 不满足约束，或交互次数超过 $25000$ 次。

当你需要让评测系统帮你做大小比较时，按以下格式输出到标准输出，末尾需换行。这里 $i,j$ 是不同的正整数。

> ? $i$ $j$

评测系统的响应如下格式从标准输入给出：

> $Q$

其中 $Q$ 为整数，

- $Q=1$ 表示 $X_i<X_j$ 成立。
- $Q=0$ 表示 $X_i<X_j$ 不成立。
- $Q=-1$ 表示 $i,j$ 不满足约束，或交互次数超过 $25000$ 次。

无论是加法还是比较操作，只要评测系统的响应为 $-1$，你的程序就已被判为不正确。此时，请立即终止程序。

当黑板上只剩下一个值 $\displaystyle\sum_{i=1}^{N}A_i$ 时，请按以下格式向评测系统报告。此操作不计入交互次数。之后，请立即终止程序。

```
!
```

如果你的输出不符合上述任一格式，评测系统会返回 `-1`。

```
-1
```

此时也请立即终止程序。

## 输出格式

无

## 提示

### 约束条件

- $2\leq N\leq 1000$
- $1\leq R\leq 10^9$
- $|A_i|\leq R$
- $\left|\displaystyle\sum_{i=1}^{N}A_i\right|\leq R$
- $N,R,A_i$ 均为整数。

### 注意事项

- **每次输出后请务必刷新输出缓冲区，否则可能会导致评测结果为 TLE。**
- 输出答案后（或收到 `-1` 后）请立即终止程序，否则评测结果不确定。
- 多余的换行会被视为输出格式错误，请注意。

### 输入输出样例

以 $N=3,R=10,A_1=-1,A_2=10,A_3=1$ 为例，交互过程如下：

输入输出说明  
`3` 首先给出整数 $N$。  
`? 1 2` 进行一次大小比较。  
`1` 因为 $X_1 < X_2\ (-1 < 10)$，评测系统返回 $1$。  
`+ 1 3` 进行一次加法操作。  
`4` 评测系统将 $X_1=-1,X_3=1$ 从黑板上擦除，并写入 $X_1+X_3=0$，这是第 $4$ 次写入。  
`+ 2 4` 进行一次加法操作。  
`5` 评测系统将 $X_2=10,X_4=0$ 从黑板上擦除，并写入 $X_2+X_4=10$，这是第 $5$ 次写入。  
`!` 黑板上只剩下 $\displaystyle\sum_{i=1}^{N}A_i$，向评测系统报告。

由 ChatGPT 4.1 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：arc179_c 题解

- 作者：fcy20180201（UID 866154）
- 发布时间：2024-06-02 22:33
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/datm9bxb

第一次做出来 C 题，写个题解纪念一下（~~虽然没过 B~~）。

## 题意

狡猾的出题人有一个序列，和一个正整数 $R$，满足**数组里每一项的绝对值**和**数组总和的绝对值**都 $\le R$。但他只告诉了你数组的长度 $N$。

现在你可以执行不超过 $25000$ 次操作，每次操作都是以下两种形式之一：

1. 从数组里选两个数，删掉它们，再加入它们的和，并要保证这个和的绝对值 $\le R$。

2. 从数组里选两个数，**立即**得到它们的大小关系。

狡猾的出题人要求你执行完操作后使数组里只剩一个数。求怎么操作。

## 思路

既然每次将两个数合并时要保证这个和 $\le R$，那么其实本题的关键就是找出两个**固定的位置（这个位置可能是常数也可能和数组长度有关系）**，在任意一个满足题目中条件的数组中，这两个位置上的数的和的绝对值一定 $\le R$。

首先肯定是将数组排序。然后这两个位置无非就是最中间的两个数或者第一个数和最后一个。如果取中间的两个，有这样一组 Hack 数据：$x$ 个 $-1$ 和 $x+1$ 个 $1$（或者个数交换一下），如果把 $R$ 设为 $1$，那么最中间两个数的和 $2$ 或 $-2$ 就不符合条件了。

如果取最小和最大的，似乎找不到反例，那就证明一下。

- 如果数组里的数全部非正或非负，不妨全转化为非负，那么两边两个数的和一定 $\le$ 数组的总和 $\le R$。

- 如果有正有负，那么最小的是负数，最大的是正数。正数加负数小于正数也大于负数，绝对值还是 $\le R$。

得证！

于是每次执行操作 $1$ 时把最小的和最大的取出来加起来塞回去即可。

## 实现方法
排序：因为只能比较大小，所以使用归并排序，时间复杂度和询问次数都是 $\mathcal O(N \log N)$。

缩数组：每次取出两个数后暴力将剩下的数移位，时间复杂度 $\mathcal O(N^2)$，然后二分找到两个数的和插在哪里，时间复杂度和询问次数都是 $\mathcal O(N \log N)$，最后再暴力插入，时间复杂度 $\mathcal O(N^2)$。

所以总时间复杂度 $\mathcal O(N^2)$，询问次数 $\mathcal O(N \log N)$ 次，可过。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,p[1005],len,b[1005];
int Query(int l,int r){//比较大小
	printf("? %d %d",l,r);
	cout<<endl;
	int res;scanf("%d",&res);
	if(res==-1)exit(0);
	return res;
}
void Sort(int l,int r){//归并排序
	if(l>=r)return ;
	int mid=(l+r)>>1;
	Sort(l,mid);
	Sort(mid+1,r);
	int tot=0;
	for(int i=l,j=mid+1;i<=mid || j<=r;){
		if(i>mid)b[++tot]=p[j++];
		else if(j>r)b[++tot]=p[i++];
		else{
			int x=Query(p[i],p[j]);
			if(x)b[++tot]=p[i++];
			else b[++tot]=p[j++];
		}
	}
	for(int i=l;i<=r;i++)p[i]=b[i-l+1];
	return ;
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++)p[i]=i;
	Sort(1,n);
	len=n;
	for(int i=1;i<n;i++){//缩数组
		printf("+ %d %d",p[1],p[len]);
		cout<<endl;
		int res;scanf("%d",&res);
		if(res==-1)return 0;
		for(int j=2;j<len;j++)p[j-1]=p[j];
		int l=1,r=len-1;
		while(l<r){
			int mid=(l+r)>>1;
			if(Query(p[mid],res))l=mid+1;
			else r=mid;
		}
		for(int j=len-2;j>=l;j--)p[j+1]=p[j];
		p[l]=res,len--;
	}
	cout<<'!'<<endl;
	return 0;
}

```

---

### 题解 2：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：NegetiveEdgeWeight（UID 1210193）
- 发布时间：2026-07-16 19:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/gdee23mm

可以想到无法随便加的原因是因为两数之和的绝对值可能会超过 $R$。

发现如果选取序列中最大与最小的两数相加的绝对值一定不会超过 $R$。

:::info[证明]
反证法。

假设 $|\max{A_i}+\min{A_i}| > R$。

当 $\max{A_i}+\min{A_i} > R$ 时：

- 若 $\min{A_i}\le0$，那么 $\max{A_i}>R-\min{A_i}\ge R$，与 $|A_i|\le R$ 矛盾；

- 若 $\min{A_i}> 0$，那么 $\sum{A_i}\ge\max{A_i}+\min{A_i}>R$，与 $\sum{A_i}\le R$ 矛盾。

当 $\max{A_i}+\min{A_i} < -R$ 时：

- 若 $\max{A_i}< 0$，那么 $\sum{A_i}\le\max{A_i}+\min{A_i}<-R$，与 $|\sum{A_i}|\le R$ 矛盾；
- 若 $\max{A_i}\ge 0$，那么 $\min{A_i}<-(R+\max{A_i)}\le -R$，与 $|A_i|\le R$ 矛盾。

综上，假设不成立，故 $|\max{A_i}+\min{A_i} |\le R$。
:::

那么便可以先对序列排序，每一次把最大的和最小的加起来，再把新的数插入进序列里即可。注意插入的时候要二分，不然询问次数会超。

询问次数是 $O(n\log n)$ 的，时间复杂度 $O(n^2 \log n)$。

:::success[Code]

实现中 `a` 存储的是这个元素是第几个加入的。
```cpp
#include<bits/stdc++.h>
#define For(a,b,c) for(int a=(int)b;a<=(int)(c);a++)
#define pb push_back
using namespace std;
#define Happy cout.flush();
constexpr int N=1e5+5,MOD=998244353;
struct I{
	int num;
	operator int()const{
		return num;
	} //隐式转化为 int
	bool operator<(const I &b)const{
		cout<<"? "<<num<<" "<<b.num<<'\n';
		Happy
		int k;
		cin>>k;
		return k;
	}
};
int n,l,r;
vector<I> a;
int main(){
	cin>>n;
	For(i,1,n)
		a.pb({i});
	sort(a.begin(),a.end());
	For(i,2,n){
		cout<<"+ "<<a.front()<<" "<<a.back()<<'\n';
		Happy
		a.pop_back();
		a.erase(a.begin());
		int qwq;
		cin>>qwq;
		a.insert(lower_bound(a.begin(),a.end(),I{qwq}),I{qwq});
	}
	cout<<"!\n";
	return 0;
}
```
:::

---

### 题解 3：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-10-14 16:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/srrzkqnd

若知题。

***

先猜一手做法。我们将数字排序，每次选择最大与最小的加起来，再二分插入回原序列。时间复杂度 $O(n\log n)$。

考虑证明。若最小值与最大值异号，得到的值必定合法。若同号，则随便加都是合法的。

```cpp
/*

		2025.10.14

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define pb push_back
using namespace std;
typedef pair<int,int>P;
const int MAXN=1005,mod=998244353,inf=0x3f3f3f3f3f3f3f3f;
int n,a[MAXN],cnt;
int check(int l,int r){
	cout<<"? "<<l<<" "<<r<<endl;
	int t;cin>>t;return t;
}
bool cmp(int x,int y){return check(x,y);}
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++)a[i]=i;
	sort(a+1,a+1+n,cmp);
	for(int i=n;i>=2;i--){
		cout<<"+ "<<a[1]<<" "<<a[i]<<endl;
		cin>>cnt;
		if(i==2)break;
		int l=2,r=i-1;
		while(l<r){
			int mid=(l+r+1)>>1;
			if(check(cnt,a[mid]))r=mid-1;
			else l=mid;
		}
		if(check(cnt,a[l]))l--;
		for(int i=1;i<l;i++)a[i]=a[i+1];
		a[l]=cnt;
	}
	cout<<"!"<<endl;
	return 0;
}
```

---

### 题解 4：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：lizihan250（UID 421987）
- 发布时间：2025-05-25 16:53
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ymvjabge

首先处理简单的情况。若在某个时刻，剩余数字的数量 $n=1$，则直接报告完成。若在某个时刻，剩余数字的数量 $n=2$，则将它们相加，并报告完成。

由于每次两个数相加的结果不能超过 $R$，我们需要确保若选出的两个数相加的结果超过了 $R$，那么所有数的和一定也超过 $R$。为满足这一点，我们可以将整个数组排序，然后将最小的数与最大的数相加。

可以更进一步吗？

此时，我们考虑将从小到大的第 $2$ 个和从大到小的第 $2$ 个数相加，从小到大的第 $3$ 个和从大到小的第 $3$ 个数相加，……，从小到大的第 $k$ 个和从大到小的第 $k$ 个数相加。

考虑 $k$ 至少可以是多少。不妨设当前序列长度为 $k$，将其从小到大排序，由于 $\sum \limits_{i=1}^n A_i = \sum \limits_{i=1}^{k-1} A_i + \sum \limits_{i=k}^{n-k} A_i + \sum \limits_{i=n-k+1}^n A_i \ge -R \cdot (k-1) + (n - 2k + 1) \cdot A_k + k \cdot A_{n-k+1}$，因此，若存在满足题设的序列使得 $A_k + A_{n-k+1} > R$，则必然存在 $A_k = x$，使得 $-R \cdot (k-1) + (n - 2k + 1) \cdot x + k \cdot (R + 1 - x) \le R$，化简得 $(n - 3k) \cdot x + k \le 0$。又因为 $A_{n-k+1} = R + 1 - x \le R$，因此有 $x \ge 1$。由于 $k,x \ge 1$，因此 $n - 3k < 0$。故当 $k \le \frac{n}{3}$ 时，不存在 $x$ 满足上述条件。这也就意味着，$k$ 至少能达到 $\lfloor \frac{n}{3} \rfloor$。

完成 $k$ 次加法操作以后，会新增 $k$ 个数，我们需要将这 $k$ 个数合并到先前的序列中，并保持该序列的单调性。朴素的做法是直接将这 $k$ 个数与先前的序列合并并排序。然而，注意到，原先序列中剩余的数是单调不减的。因此，更优的做法是将新的 $k$ 个数排序，并与原先序列中剩余的数归并。重复上述两步，直到序列中剩余的数的数量不超过 $2$。

排序使用归并排序。用时函数 $T(n) = O(n) + O(n \log n) + O(n) + T(n \cdot \frac{2}{3})$，因此时间复杂度为 $O(n \log n)$。加法操作共 $N - 1$ 次，每次合并两个长度之和为 $l$ 的数组时，比较次数不超过 $l - 1$。经计算，总操作次数不超过 $18254$ 次。

值得一提的是，STL 里自带的 `std::sort` 在排序元素较少时会使用冒泡排序或插入排序，导致询问次数显著增加。实际测试下在 $61$ 行以及 $82$ 行使用 `std::sort` 相较于归并排序会多使用 $2000$ 次左右的询问。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int Maxn=1000;
int con[(Maxn<<1)+10];
bool cmp(int x,int y)
{
    cout<<"? "<<x<<" "<<y<<endl;
    int res;
    cin>>res;
    if(res==-1) exit(0);
    return res;
}
void qsort(int *st,int beg,int end)
{
    if(beg==end) return;
    int mid=(beg+end)>>1;
    qsort(st,beg,mid);
    qsort(st,mid+1,end);
    int l=beg,r=mid+1,tmp=beg-1;
    while(l<=mid&&r<=end)
    {
        int x=*(st+l),y=*(st+r);
        if(cmp(x,y))
        {
            tmp++;
            con[tmp]=x;
            l++;
        }
        else
        {
            tmp++;
            con[tmp]=y;
            r++;
        }
    }
    while(l<=mid)
    {
        tmp++;
        con[tmp]=*(st+l);
        l++;
    }
    while(r<=end)
    {
        tmp++;
        con[tmp]=*(st+r);
        r++;
    }
    for(int i=beg;i<=end;i++)
        *(st+i)=con[i];
    return;
}
int n,m,cnt,r;
int nums[(Maxn<<1)+10],l[(Maxn<<1)+10],p[(Maxn<<1)+10];
int main()
{
    cin>>n;
    m=n;
    cnt=n;
    for(int i=1;i<=n;i++)
        nums[i]=i;
    qsort(nums,1,n);
    while(m>2)
    {
        r=0;
        for(int i=1;i<=(m+1)/3;i++)
        {
            cout<<"+ "<<nums[i]<<" "<<nums[m-i+1]<<endl;
            r++;
            cnt++;
            cin>>l[r];
            if(l[r]==-1) exit(0);
            l[r]=cnt;
        }
        int x=(m+1)/3+1,y=m-(m+1)/3,tmp=0;
        while(x<=y)
        {
            tmp++;
            nums[tmp]=nums[x];
            x++;
        }
        m=tmp;
        qsort(l,1,r);
        tmp=0;
        int l1=1,l2=m,r1=1,r2=r;
        while(l1<=l2&&r1<=r2)
        {
            if(cmp(nums[l1],l[r1]))
            {
                tmp++;
                p[tmp]=nums[l1];
                l1++;
            }
            else
            {
                tmp++;
                p[tmp]=l[r1];
                r1++;
            }
        }
        while(l1<=l2)
        {
            tmp++;
            p[tmp]=nums[l1];
            l1++;
        }
        while(r1<=r2)
        {
            tmp++;
            p[tmp]=l[r1];
            r1++;
        }
        m=tmp;
        for(int i=1;i<=m;i++)
            nums[i]=p[i];
    }
    if(m==2) cout<<"+ "<<nums[1]<<" "<<nums[2]<<endl;
    cout<<"!"<<endl;
    return 0;
}
```

---

### 题解 5：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：Shellchen（UID 935896）
- 发布时间：2026-07-17 10:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a6vqc2g1

先用 `std::stable_sort` 给所有的元素排序，这里需要 $N \log N$ 次。

之后，考虑最大值与最小值：

- 如果异号：加起来绝对值显然一定不超过 $R$。
- 如果同号：总和绝对值不超过 $R$，他俩的和肯定绝对值也不超过 $R$。

所以我们可以把它们加起来。

之后就是 $N-1$ 个数的子问题了，但是我们还得排序。二分位置插排即可。这里总共也是 $N \log N$。

总共 $2N \log N \approx 20000$ 次交互，随便跑。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define vct basic_string
const int N=3e5+10,mod=998244353;
int a[N];
bool cmp(int x,int y)
{
	cout<<"?"<<' '<<x<<' '<<y<<endl;
	int r;
	cin>>r;
	return r;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n;
	cin>>n;
	for(int i=1;i<=n;i++) a[i]=i;
	stable_sort(a+1,a+n+1,cmp);
	for(int i=n;i>=2;i--)
	{
		cout<<"+"<<' '<<a[1]<<' '<<a[i]<<endl;
		int p;
		cin>>p;
		if(i==2)
		{
			cout<<"!"<<endl;
			return 0;
		}
		int l=2,r=i-1;
		while(l<=r)
		{
			int mid=l+r>>1;
			if(cmp(a[mid],p)) l=mid+1;
			else r=mid-1;
		}
		for(int j=1;j<r;j++) swap(a[j],a[j+1]);
		a[r]=p;
	}
	return 0;
}
```
:::

---

### 题解 6：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：xlaser（UID 629342）
- 发布时间：2026-07-16 21:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/88hj8tl1

先排序，然后每次选最小和最大的数相加且通过二分确定结果在新序列中的位置，直到序列只剩一个数。

每次最小最大的和显然不会超过 $R$。

排序需要 $n \log n$ 级别的交换次数，我选择了归并排序。

:::success[代码]
```cpp
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;

int n;
vector<int> a;
int b[1010];

int add(int i,int j){
    cout<<"+ "<<i<<' '<<j<<endl;
    int x;
    cin>>x;
    if(x==-1){
        assert(0);
    }
    return x;
}

int ask(int i,int j){
    cout<<"? "<<i<<' '<<j<<endl;
    int x;
    cin>>x;
    if(x==-1){
        assert(0);
    }
    return x;
}

void sort(int l,int r){
    if(l==r){
        return;
    }
    int mid=(l+r)/2;
    sort(l,mid);
    sort(mid+1,r);
    int cnt=l;
    for(int i=l,j=mid+1;i<=mid || j<=r;){
        if(i>mid){
            b[cnt++]=a[j++];
        }else if(j>r){
            b[cnt++]=a[i++];
        }else{
            if(ask(a[i],a[j])){
                b[cnt++]=a[i++];
            }else{
                b[cnt++]=a[j++];
            }
        }
    }
    for(int i=l;i<=r;i++){
        a[i]=b[i];
    }
}

int main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        a.push_back(i);
    }
    sort(0,n-1);
    for(int i=1;i<n;i++){
        add(a.front(),a.back());
        a.pop_back();
        a.erase(a.begin());
        int l=0,r=a.size()-1;
        int ans=a.size();
        while(l<=r){
            int mid=(l+r)/2;
            if(ask(n+i,a[mid])){
                ans=mid;
                r=mid-1;
            }else{
                l=mid+1;
            }
        }
        a.insert(a.begin()+ans,n+i);
    }
    cout<<"!"<<endl;
    return 0;
}
```
:::

---

### 题解 7：[ARC179C] Beware of Overflow 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2024-07-01 19:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s7e39gmd

~~第一次接触互动问题……~~

# 思路

考虑先用 sort 排个序，在排序中的 cmp 里执行第二种交互，也就是询问。大概要用掉 $N \log N$ 次交互机会。

接着我们选择最大的值和最小的值进行相加，因为最大的值和最小的值的和一定满足它的条件。

## 证明

若它们都是正数或都是负数的话，显而易见是满足的，因为题目保证了所有的数字的和的绝对值都满足条件。

若它们一个是负数，一个是正数的话，它们一定会抵消一部分。又因为题目保证了每个数字的绝对值都是满足的，那么抵消了一部分后就不可能不满足了。

------------

我们让最大值和最小值相加后，会出现一个新的值。为了让交互次数尽量的少，肯定不能再用 sort 全部排一次序，次数肯定会超；也不能逐个去比较后再插入，次数还是不够；只能运用二分来找到这个新数值的插入位置，再 $O(N)$ 插入。

这样做，交互次数会是 $2 \times N \log N$ 次，细算下来，是 $20000$ 次左右。题目给出的限制是 $25000$ 次，没问题。

时间复杂度吧，只要 $O(N \log N + N^2 \log N)$ 就行，其实就可以看作 $O(N^2 \log N)$ 嘛。

# 代码

要记得注意一下输入输出的格式哈~

```
#include<bits/stdc++.h>
using namespace std;
const int N = 1e6+5;
int n,l,r,p[N],a,b,k,kk,ll,rr,s;
bool cmp(int x,int y){
    printf("? %d %d\n",x,y);
    fflush(stdout);
    scanf("%d",&kk);
    return kk==1?1:0;
}
void Insert(int m,int o){
    r++;
    for(int i=r;i>m;i--)p[i]=p[i-1];
    p[m]=o;
}
int main(){
    scanf("%d",&n);
    l=1,r=n;
    for(int i=1;i<=n;i++)p[i]=i;
    sort(p+1,p+n+1,cmp);
    n--;
    while(n--){
        a=p[l],b=p[r];l++,r--;
        printf("+ %d %d\n",a,b);
        fflush(stdout);
        scanf("%d",&k);
        ll=l,rr=r,s=r+1;
        while(ll<=rr){
            int mid=(ll+rr)/2;
            if(cmp(k,p[mid]))s=mid,rr=mid-1;
            else ll=mid+1;
        }
        Insert(s,k);
    }
    printf("!\n");
    fflush(stdout);
    return 0;
}
```

[提交记录](https://atcoder.jp/contests/arc179/submissions/54787308)

---

### 题解 8：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：TP2010（UID 1636468）
- 发布时间：2026-04-09 15:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9wj83gm1

**[更好的阅读体验](https://www.cnblogs.com/TP2010/articles/19841149)**

**[题目传送门](https://www.luogu.com.cn/problem/AT_arc179_c)**

首先，对于合并操作要求 $|X_i+X_j|\le R$，这里 $R$ 的大小是未知的（好像知道也没啥用），如果 $X_i,X_j$ 是同号的话，说不好加起来就超了。

注意到，如果 $X_i,X_j$ 是异号的话，由于有 $|X_i|\le R,|X_j|\le R$，所以 $|X_i+X_j|\le R$ 一定成立。

但是，我们似乎还是无法得到 $X$ 的正负。考虑极端情况，设 $X_i$ 为最小值，$X_j$ 为最大值。这两个数显然是最有可能异号的。

如果 $X_i,X_j$ 同号，那么所有的 $X$ 同号，再加上 $|\sum X|\le R$，所以 $|X_i+X_j|\le R$，可以合并。

如果 $X_i,X_j$ 异号，那么就满足条件。

想要获取最大值和最小值的位置，正好我们可以问 $X$ 之间的相对大小，考虑使用这个作为比较函数排序（交互题老套路了）。

这样，只要我们不断合并最大值和最小值，就可以完成此题。

但还存在一个问题，合并会产生新的 $X$，我们不能每次都排一遍。其实只要二分它的排名再插入即可，使用 vector 来维护所有位置的相对大小。

次数为 $2n\log n+n-1$，时间复杂度 $O(n^2)$。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
const int N=1005;
int T;
inline int cmp(int x,int y){
    assert(T<25000);++T;
    cout<<"? "<<x<<" "<<y<<endl;
    int res;cin>>res;assert(res!=-1);
    return res;
}
inline int add(int x,int y){
    assert(T<25000);++T;
    cout<<"+ "<<x<<" "<<y<<endl;
    int res;cin>>res;assert(res!=-1);
    return res;
}
int n,p[N],q[N];
vector <int> rk;
void merge_sort(int l,int r){
    if (l>=r) return ;
    int mid=l+r>>1;
    merge_sort(l,mid),merge_sort(mid+1,r);
    int i=l,j=mid+1,k=0;
    while (i<=mid&&j<=r)
        if (cmp(p[i],p[j])) q[k++]=p[i++];
        else q[k++]=p[j++];
    while (i<=mid) q[k++]=p[i++];
    while (j<=r) q[k++]=p[j++];
    for (int i=l,j=0;i<=r;i++,j++) p[i]=q[j];
}
int main(){
    cin>>n;
    for (int i=1;i<=n;i++) p[i]=i;
    merge_sort(1,n);
    for (int i=1;i<=n;i++) rk.push_back(p[i]);
    while (rk.size()>1){
        int x=*rk.begin(),y=*rk.rbegin(),z=add(x,y);
        rk.pop_back(),rk.erase(rk.begin());
        int l=0,r=rk.size()-1,mid,ans=rk.size();
        while (l<=r){
            mid=l+r>>1;
            if (cmp(z,rk[mid])) r=mid-1,ans=mid;
            else l=mid+1;
        }
        rk.insert(rk.begin()+ans,z);
    }
    cout<<"!"<<endl;
    return 0;
}
```
:::

---

### 题解 9：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：_cbw（UID 1188782）
- 发布时间：2024-11-01 17:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8fmonbqo

由于题目只给出各个数的大小关系，可以~猜出~分析出结论：每次选最大数与最小数做加法。

考虑证明。设当前有 $k$ 个数，分别为 $A_1 \le A_2 \le A_3 \le \cdots \le A_k$。

- 当 $A_1 \ge 0$，即所有 $A_i$ 非负，由题目条件，可知 $\sum_{i = 1}^k A_i \le R$，符合题意。
- 当 $A_k \le 0$，即所有 $A_i$ 非正，同上可知符合题意。
- 当 $A_1 < 0 < A_k$，则 $|A_1 + A_k| \le \max \{ |A_1|,|A_k| \} \le R$，符合题意。

综上，该策略正确。

Code:
```cpp
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

inline bool asklt(const int &x, const int &y)
{
    int res;
    cout << "? " << x << ' ' << y << endl;
    cin >> res;
    if (res == -1)
        exit(0);
    return (res == 1);
}
inline int askadd(const int &x, const int &y)
{
    int res;
    cout << "+ " << x << ' ' << y << endl;
    cin >> res;
    if (res == -1)
        exit(0);
    return res;
}

vector<int> vec;

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr), cout.tie(nullptr);
    int n;
    cin >> n;
    vec.reserve(n);
    for (int i = 1; i <= n; ++i)
        vec.push_back(i);
    sort(vec.begin(), vec.end(), asklt);
    int u, v, p;
    while (--n)
    {
        u = vec.front(), v = vec.back();
        vec.pop_back(), vec.erase(vec.begin());
        p = askadd(u, v);
        vec.insert(lower_bound(vec.begin(), vec.end(), p, asklt), p);
    }
    cout << "!\n";
    return 0;
}
```

---

### 题解 10：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-28 11:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/guljeexb

## [ARC179C Beware of Overflow](https://www.luogu.com.cn/problem/AT_arc179_c)

> 交互题。交互库有一个正整数 $k$ 和长为 $n$ 的序列 $a_i$。保证 $|a_i| \le k, \left|\sum \limits_{i=1}^n a_i\right| \le k$。你可以进行如下两种操作：
>
> - 选择 $i,j$，删去 $a_i,a_j$ 并加入 $a_i+a_j$，要求 $|a_i+a_j| \le k$；
> - 选择 $i,j$，查询 $a_i<a_j$ 是否成立。
>
> 你的目标为序列中仅剩 $1$ 个数。
>
> $n \le 10^3$，满分操作次数 $2.5 \times 10^4$，交互库非自适应。

容易发现在不知道任何信息的情况下做操作一是找死。

注意到操作次数为 $n \log n$ 级别，考虑利用操作二将序列排序。

接下来，考虑每轮选择最小值和最大值相加，可以讨论正负证明合法。重复 $n-1$ 轮即可。

此时需要修正序列的有序性，考虑二分找插入位置，然后暴力模拟，复杂度可以接受。操作次数为 $2 n \log n$，可以通过。

:::::info[代码]
```cpp line-numbers
bool ask(int x, int y) {
    cout << "? " << x << ' ' << y << endl;
    int a; cin >> a;
    return a;
}
int add(int x, int y) {
    cout << "+ " << x << ' ' << y << ' ' << endl;
    int a; cin >> a;
    return a;
} 
int n;

void _main() {
    cin >> n;
    deque<int> a(n);
    iota(a.begin(), a.end(), 1);
    stable_sort(a.begin(), a.end(), ask);
    for (int i = 1; i < n; i++) {
        int x = a.front(), y = a.back(), z = add(x, y);
        a.pop_front(), a.pop_back();
        a.insert(lower_bound(a.begin(), a.end(), z, ask), z);
    }
    cout << "!" << endl;
}
```
:::::

---

### 题解 11：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：fydj（UID 793777）
- 发布时间：2024-06-06 07:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xknzba3w

### 思路

可以先把所有的 $A$ 排个序，可以使用归并排序，比较次数 $O(n\log n)$。

然后最小的加上最大的，一定可以符合条件：

如果同正或同负，因为所有数之和的绝对值小于等于 $R$，两端的数之和的绝对值也一定小于等于 $R$；

否则，一正一负的绝对值小于等于 $R$，加起来绝对值也一定小于等于 $R$。

每一次加入一个新的数就二分一个位置，把新的数插入进去，次数也是 $O(n\log n)$。

加起来，总比较次数是 $O(2n\log n)$，大约是 $2000$，可以过。

### 一种优化

记录一下已经比较的两个数和比较的结果，如果这次要比较的两个数已经比较了，那么就直接把结果返回，但作用不大。

### 额外的优化

传递闭包，如果 $a<b$，$b<c$，那么 $a<c$​。

### 代码

```cpp
map<pii,bool> has={};
bool ask(int x,int y) {
	if(x==y) return false;
	if(has.count(make_pair(x,y))) return has[make_pair(x,y)];
	cout<<"? "<<x<<" "<<y<<endl; cout.flush();
	int v; cin>>v;
	has[make_pair(x,y)]=v;
	has[make_pair(y,x)]=!v;
	return v;
}
void merge_sort(int l,int r) {
	if(l==r) return ;
	int mid=l+r>>1;
	merge_sort(l,mid);
	merge_sort(mid+1,r);
	int i,pa,pb;
	va[0]=0; for(i=l;i<=mid;++i) va[++va[0]]=p[i];
	vb[0]=0; for(i=mid+1;i<=r;++i) vb[++vb[0]]=p[i];
	for(i=l,pa=pb=1;i<=r;++i) {
		if(pa<=va[0]&&(pb>vb[0]||ask(va[pa],vb[pb])))
			p[i]=va[pa++];
		else p[i]=vb[pb++];
	}
	return ;
}
void del(int x) {
	int i;
	for(i=1;i<list[0];++i) swap(list[i],list[i+1]);
	--list[0];
	return ;
}
void ins(int x,int p) {
	int i;
	for(i=list[0];i>x;--i) swap(list[i+1],list[i]);
	list[x+1]=p; ++list[0]; return ;
}
int main()
{
	int i,np,l,r,mid,ans;
	cin>>n;
	for(i=1;i<=n;++i) p[i]=i;
	merge_sort(1,n);
	for(i=1;i<=n;++i) list[++list[0]]=p[i]; np=n;
	while(list[0]>1) {
		cout<<"+ "<<list[1]<<" "<<list[list[0]]<<endl; cout.flush();
		cin>>np,--list[0],del(1);
		if(!list[0]) break;
		l=1,r=list[0],ans=0;
		while(l<=r) {
			mid=l+r>>1;
			if(ask(list[mid],np)) ans=max(ans,mid),l=mid+1;
			else r=mid-1;
		}
		ins(ans,np);
	}
	cout<<"!"<<endl; cout.flush();
	return 0;
}
```

---

### 题解 12：AT_arc179_c 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2024-09-17 22:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qz1djzln

很好的交互题。

首先我们需要保证选择相加的两个数的绝对值 $<R$，很容易想到把最大值和最小值相加，证明如下：

+ 若 $A$ 均为正数且最大值加最小值的绝对值 $\ge R$，由于 $A$ 均为正数，既然最大值加最小值的都 $\ge R$ 了，那么 $A$ 的和也 $\ge R$ 了，与题意矛盾。

+ 若 $A$ 有负有正且最大值加最小值的绝对值 $\ge R$，由于 $\forall i\in[1,n],|A_i|<R$，因此这两个数的和的绝对值也 $<R$，不存在他们的和 $\ge R$ 的情况。

+ 若 $A$ 均为负数且最大值加最小值的绝对值 $\ge R$，由于 $A$ 均为负数，因此最大值加最小值 $\le -R$。既然最大值加最小值的都 $\le -R$ 了，那么 $A$ 的和也 $\le -R$ 了，与题意矛盾。

因此把最大值和最小值相加的绝对值不会 $\ge R$。所以我们先给 $A$ 排个序，每次把最大值和最小值相加，再二分把新得到的数插入到 $A$ 中，不断循环即可。

这里排序我们可以直接写一个 cmp 函数，内容就是询问两个数的大小关系并返回结果。注意直接用 sort 比较次数的常数可能很大，因此要手写归并排序，询问次数可以稳定在 $n\log n$，每次插入二分，一共询问 $n\log n$ 次，总询问次数为 $n\log n$，时间复杂度 $O(n^2)$，可以通过。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,t[1005];
vector<int>v;
bool cmp(int x,int y)
{
	int res;
	cout<<"? "<<x<<" "<<y<<endl;
	cin>>res;
	return res;
}
void sort(int l,int r)
{
	if(l==r) return;
	int mid=(l+r)>>1;
	sort(l,mid);
	sort(mid+1,r);
	int i=l,j=mid+1,k=l;
	while(i<=mid&&j<=r)
	{
		if(cmp(v[i],v[j])) t[k++]=v[i++];
		else t[k++]=v[j++];
	}
	while(i<=mid) t[k++]=v[i++];
	while(j<=r) t[k++]=v[j++];
	for(int i=l;i<=r;i++) v[i]=t[i];
	return;
}
int main()
{
	ios::sync_with_stdio(0);
	cin>>n;
	v.resize(n+1);
	for(int i=1;i<=n;i++) v[i]=i;
	sort(1,n);//对数组进行排序，这里选用vector是因为方便插入
	while(n>1)
	{
		cout<<"+ "<<v[1]<<" "<<v[n]<<endl;
		v.erase(v.begin()+n);
		v.erase(v.begin()+1);
		//删除最大值和最小值
		n-=2;
		int pos;
		cin>>pos;
		int l=1,r=n+1,mid;
		while(l<r)//二分插入位置
		{
			mid=(l+r)>>1;
			if(cmp(v[mid],pos)) l=mid+1;
			else r=mid;
		}
		v.insert(v.begin()+l,pos);//插入新的数字
		n++;
	}
	cout<<"!"<<endl;
	return 0;
}
```

---

### 题解 13：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：SFlyAer（UID 489890）
- 发布时间：2024-06-27 15:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/34q4ctvj

先说一个错误的做法。

很容易想到，第一次一定要先排一个序，否则比较难搞。排完序我们首尾配对一直到中间，配成 $\frac{len}{2}$ 个数（原先 $len$ 个数），再排序，重复这个过程。

为什么是错的呢？考虑一个例子：$n=4,r=10,a=\{-10,5,6,9\}$。这样 $|5+6|>r=10$，所以不行。

但是我们发现如果只是首尾配对，不配对其他的，一定是可行的。因为：如果都是正数，很显然；如果一个复一个整，加起来一定不超过绝对值的最大值。我们配对以后直接二分插入的位置就可以了。

关于排序有一个 stl 的技巧：`stable_sort(id+1,id+1+n,cmp);`，其中 `cmp` 函数中询问。

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;

const int N = 1e3+3;

int n,id[N],id2[N];

bool ask(int x,int y){
	cout<<"? "<<x<<" "<<y<<endl;
	cout.flush();
	bool f;
	cin>>f;
	return f;
}

bool cmp(int x,int y){
	return ask(x,y);
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);

	cin>>n;
	for (int i=1; i<=n; i++){
		id[i]=i;
	}
	stable_sort(id+1,id+1+n,cmp);
	while (n>1){
		cout<<"+ "<<id[1]<<" "<<id[n]<<endl;
		cout.flush();
		int x;
		cin>>x;
		int l=1,r=n;
		while (l+1<r){
			int mid=l+r>>1;
			if (ask(x,id[mid])){
				r=mid;
			}
			else{
				l=mid;
			}
		}
		for (int i=2; i<=l; i++){
			id2[i-1]=id[i];
		}
		id2[l]=x;
		for (int i=l+1; i<=n-1; i++){
			id2[i]=id[i];
		}
		for (int i=1; i<=n; i++){
			id[i]=id2[i];
		}
		n--;
	}
	cout<<"!"<<endl;
	cout.flush();
	return 0;
}
```

---

### 题解 14：arc179_c

- 作者：a_sad_soul（UID 456675）
- 发布时间：2024-06-11 21:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y2ed10oo

看到这个数据范围，显然的，我们需要用到快速排序先让数组变得有序。然后约束条件我们每次取有序序列中最大的和最小的，得到的新数用二分查找插入重复此过程知道数组内元素仅剩最多一个即可。

这个过程可以直接使用 STL 大法， 避免写这么多代码。

```cpp 
#include<bits/stdc++.h>
using namespace std;
bool Cmp(int a,int b){
    printf("? %d %d\n",a,b);fflush(stdout);
    int x=0;scanf("%d",&x);
    return x;
}
int ask(int a,int b){
    printf("+ %d %d\n",a,b);fflush(stdout);
    int pos;scanf("%d",&pos);
    return pos;
}
deque<int>q;
int n;

int main(){
    scanf("%d",&n);
    for(int i=1;i<=n;++i)q.push_back(i);
    sort(q.begin(),q.end(),Cmp);
    while(q.size()>1){
        int x=q.front(),y=q.back();q.pop_front(),q.pop_back();
        int mid=ask(x,y);
        q.insert(lower_bound(q.begin(),q.end(),mid,Cmp),mid);
    }
    printf("!\n");
    fflush(stdout);
    return 0;
}

```

---

### 题解 15：[ARC179C] Beware of Overflow 题解

- 作者：Oracynx（UID 754324）
- 发布时间：2024-06-07 17:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/weyob1fq

## [ARC179C] Beware of Overflow 题解

### 思路分析

题目给出了我们 $2$ 种交互方式：

- `+ x y` 将 $a_z \gets a_x + a_y$，返回 $z$。
- `? x y` 返回 $a_x < a_y$。

对于第二种操作，可以视为给了我们一个比较函数，如下：

```cpp
bool cmp(int x, int y)
{
    printf("? %d %d\n", x, y);
    fflush(stdout);
    int r = 0;
    scanf("%d", &r);
    return r == 1;
}
```

接着，对于 $|a_i| \in [-R, R], |\sum_{i = 1}^{n}a_i| \in [-R, R]$，显然 $a_1 + a_n \in [-R, R]$​，证明如下：

---

$$
a_i \ge 0 \\
S = \sum_{i = 1}^{n}, T = \sum_{i = 2}^{n - 1} \\
\because 0 \le S \le R, a_i \ge 0 \\
\therefore T \le S \\
\because S \le R, T \le S \\
\therefore a_1 + a_n = S - T \le R \\
\because a_i \ge 0 \\
\therefore 0 \le a_1 + a_n \le R \Rightarrow a_1 + a_n \in [-R, R]
$$

---

$$
a_i \le 0 \\
S = \sum_{i = 1}^{n}, T = \sum_{i = 2}^{n - 1} \\
\because 0 \ge S \ge -R, a_i \le 0 \\
\therefore T \ge S \\
\because S \ge R, T \ge S \\
\therefore a_1 + a_n = T - S \ge R \\
\because a_i \le 0 \\
\therefore 0 \ge a_1 + a_n \ge R \Rightarrow a_1 + a_n \in [-R, R]
$$

---

$$
a_1 \le 0, a_n \ge 0 \\
\because a_1 \le 0, a_n \ge 0 \\
\therefore |a_1 + a_n| = ||a_1| - |a_n|| \\
\because |a_1| \in [0, R], |a_n| \in [0, R] \\
\therefore ||a_1| - |a_n|| \le R \Rightarrow a_1 + a_n \in [-R, R]
$$

---

所以，$|a_i| \in [-R, R], |\sum_{i = 1}^{n}a_i| \in [-R, R] \Rightarrow |a_1 + a_n| \in [-R, R]$。

我们每次选择最小的数字和最大的数字即可。

随便抓出一只数据结构维护即可。（比较次数不能大于 $\log n$）

但是 $n \le 10^3$，所以我们使用二分后 $O(N)$ 插入即可。

但数据结构可以做到 $n \le 10^5$ 的。

### 代码实现

```cpp
#include <algorithm>
#include <cstdio>
constexpr int MaxN = 1e6 + 5;
int n;
int l, r;
int p[MaxN];
bool cmp(int x, int y)
{
    printf("? %d %d\n", x, y);
    fflush(stdout);
    int r = 0;
    scanf("%d", &r);
    return r == 1;
}
void insert(int x, int y)
{
    r++;
    for (int i = r; i > x; i--)
    {
        p[i] = p[i - 1];
    }
    p[x] = y;
}
int main()
{
    scanf("%d", &n);
    l = 1;
    r = n;
    for (int i = 1; i <= n; i++)
    {
        p[i] = i;
    }
    std::sort(p + 1, p + 1 + n, cmp);
    for (int i = 1; i <= n - 1; i++)
    {
        int x, y;
        x = p[l];
        y = p[r];
        l++;
        r--;
        printf("+ %d %d\n", x, y);
        fflush(stdout);
        int k = 0;
        scanf("%d", &k);
        int a, b;
        a = l;
        b = r;
        int res = r + 1;
        for (; a <= b;)
        {
            int mid = (a + b) / 2;
            if (cmp(k, p[mid]))
            {
                res = mid;
                b = mid - 1;
            }
            else
            {
                a = mid + 1;
            }
        }
        insert(res, k);
    }
    printf("!\n");
    fflush(stdout);
    return 0;
}
```

---

### 题解 16：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：ran_qwq（UID 743048）
- 发布时间：2024-06-06 20:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s0l3netg

先把 $a$ 排个序，花费 $n\log n$ 次操作。

重复以下操作直到 $a$ 大小为 $1$：

+ 求 $a$ 中最小的数 $mn$ 与最大的数 $mx$ 之和，并擦掉这两个数。显然不会超出范围。证明：
	+ 根据题目条件，$|mn|\le r$，$|mx|\le r$，并且 $|\sum a_i|\le r$。
   + 如果 $mn$ 和 $mx$ 同号或有一个以上为 $0$，则 $|mn+mx|\le|\sum a_i|\le r$。
   + 否则 $mn<0,mx>0$。
     + 如果 $|mn|\le|mx|$，则 $|mn+mx|=mn+mx<mx\le r$。
     + 否则 $|mn|>mx$，则 $|mn+mx|=-mn-mx\le-mx\le r$。
+ 将结果 $res$ 二分一个位置插入，保证 $a$ 仍有序，单次花费 $\log n$ 次操作。

一共 $2n\log n$ 次操作，大约是 $20000$ 次。

```cpp
int n,siz,a[N],b[N],c[N],d[N];
bool cmp(int x,int y) {if(x==y) return 0; printf("? "),wr(x," "),wr(y,"\n"),fflush(stdout); return rd();}
int add(int x,int y) {printf("+ "),wr(x," "),wr(y,"\n"),fflush(stdout); return rd();}
void QwQ() {
	n=siz=rd(),srand(time(0)); for(int i=1;i<=n;i++) a[i]=i; sort(a+1,a+1+n,cmp);
	for(int t=1;t<n;t++) {
		int cur=add(a[1],a[siz]); siz--;
		for(int i=2;i<=siz;i++) a[i-1]=a[i]; int l=1,r=siz-1,mid;
		while(l<=r) mid=l+r>>1,cmp(cur,a[mid])?r=mid-1:l=mid+1;
		for(int i=siz;i>l;i--) a[i]=a[i-1]; a[l]=cur;
	}
	puts("!"),fflush(stdout);
}
```

---

### 题解 17：[ARC179C] Beware of Overflow 题解

- 作者：Exp10re（UID 403069）
- 发布时间：2024-06-06 18:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/30nh8w2c

有趣交互题。

## 解题思路

注意到对数列进行排序的操作次数是 $O(n\log n)$ 级别的。

考虑以下做法：先进行排序，每次取最大最小值相加，将和加入数列直到数列仅有一个数为止。

操作次数是 $O(2n\log n + n)$ 的，显然可以通过。

- 最大最小值相加 $\leq R$ 的正确性证明：
  - 记最大最小值分别为 $m_1,m_2$，所有数的和为 $S$。
  - 若 $m_1,m_2$ 不同正负，其和绝对值一定比两者绝对值较大的一个的绝对值要小，即 $|m_1+m_2|\leq \max(|m_1|,|m_2|)$，又因为 $|m_1|,|m_2|\leq m$，所以 $|m_1+m_2|\leq m$ 成立得证。
  - 若 $m_1,m_2$ 同正负，则显然 $S$ 与 $m_1,m_2$ 也同正负。记 $k=S-m_1-m_2$，易得 $|k|=|S|-|m_1+m_2|$，则有 $|k|\leq R$。又因为 $|S|\leq R$，所以 $|S|-|k|\leq R$，即 $|m_1+m_2|\leq m$ 成立，得证。
  
## 代码

值得注意的是，Atcoder 上使用 `printf+fflush(stdout)` 很容易因为未知原因挂掉。建议使用 `cout+endl`。

```cpp
#include<bits/stdc++.h>
using namespace std;
const long long MAXN=1010;
long long a[MAXN],n,l[MAXN],lcnt,r[MAXN],rcnt,m;
bool cmp(long long ta,long long tb)
{
	long long ans;
	cout<<"? "<<ta<<" "<<tb<<endl;
//	printf("? %lld %lld\n",ta,tb);
//	fflush(stdout);
	scanf("%lld",&ans);
	if(ans==-1)
	{
		exit(0);
		return false;
	}
	if(ans==1)
	{
		return true;
	}
	else
	{
		return false;
	}
}
void del()
{
	long long i,j;
	for(i=1;i<=n-2;i++)
	{
		a[i]=a[i+1];
	}
	a[n]=a[n-1]=0;
	n-=2;
	return;
}
long long merge(long long ta,long long tb)
{
	long long ans;
	cout<<"+ "<<ta<<" "<<tb<<endl;
//	printf("+ %lld %lld\n",ta,tb);
//	fflush(stdout);
	scanf("%lld",&ans);
	del();
	if(ans==-1)
	{
		exit(0);
		return -1;
	}
	return ans;
}
void inc(long long x)
{
	long long l=1,r=n,mid,ans=n+1;
	while(l<=r)
	{
		mid=(l+r)/2;
		if(cmp(x,a[mid]))
		{
			ans=mid;
			r=mid-1;
		}
		else
		{
			l=mid+1;
		}
	}
	long long i;
	for(i=n;i>=ans;i--)
	{
		a[i+1]=a[i];
	}
	a[ans]=x;
	n++;
	return;
}
int main()
{
	long long i;
	scanf("%lld",&m);
	for(i=1;i<=m;i++)
	{
		inc(i);
	}
	while(n>=2)
	{
		inc(merge(a[1],a[n]));
	}
	cout<<"!"<<endl;
//	printf("!");
//	fflush(stdout);
	return 0;
}
```

---

### 题解 18：题解：AT_arc179_c [ARC179C] Beware of Overflow

- 作者：DanielDingDang（UID 479448）
- 发布时间：2024-06-14 11:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/694e7iup

这是一道很有意思的交互题。

一上来我的思路是这样的：每次处理 $n$ 个数的时候，就把他从小到大排序，然后一个指针从头到尾，一个指针从尾到头，把他们加起来。

但是却得到了 WA。

仔细分析一下原因：其实有一个明显更优的方法，每一次把和放进去的时候，就重新进行一次排序。这样，我们就可以用堆维护操作了。

但是还是得到了 WA，原因是操作数量过多。

然后我就看了一下 Solution，发现了问题所在：因为我维护了两个堆，所以有两倍的常数，这对操作的步数也有影响。于是，我们考虑利用二分，对每一个读入进来的数做插入排序。插入时可以用 `lower_bound` 优化。

于是便通过了本题。

```
#include <bits/stdc++.h>
using namespace std;

map<pair<int, int>, bool> mp;

bool cmp(const int& _1, const int& _2)
{
	if (mp.count({_1, _2})) return mp[{_1, _2}];
	cout << "? " << _1 << " " << _2 << endl;
	int x;
	cin >> x;
	mp[{_1, _2}] = x;
	mp[{_2, _1}] = x ^ 1;
	return x;
} 
int query(int a, int b)
{
	cout << "+ " << a << " " << b << endl;
	int P;
	cin >> P;
	return P;
} 

deque<int> q;

int main()
{
	int n;
	cin >> n;
	for (int i = 1; i <= n; i ++ ) q.push_back(i);
	sort(q.begin(), q.end(), cmp);
	while (q.size() >= 2)
	{
		int x = q.front();
		int y = q.back();
		q.pop_front(); q.pop_back();
		int mid = query(x, y);
		q.insert(lower_bound(q.begin(), q.end(), mid, cmp), mid);
	}
	cout << "!" << endl;
	return 0;
}
```

---

